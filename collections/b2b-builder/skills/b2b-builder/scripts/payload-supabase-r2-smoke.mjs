#!/usr/bin/env node

import { createHash, randomUUID } from 'node:crypto'

const fixtureBytes = Buffer.from(
  'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M/wHwAF/gL+X7H5WQAAAABJRU5ErkJggg==',
  'base64',
)

function usage() {
  return `Usage: node payload-supabase-r2-smoke.mjs [--dry-run]

Required environment:
  B2B_DEPLOYMENT_ENV=preview|production
  DATABASE_PROVIDER=postgres
  DATABASE_URL=postgres://...
  MEDIA_STORAGE_PROVIDER=r2
  R2_PUBLIC_MEDIA_BUCKET=<current website bucket>
  R2_PUBLIC_MEDIA_URL=https://...
  PAYLOAD_BASE_URL=https://...
  PAYLOAD_CONTENT_API_KEY=<website content-agent key>

Optional environment:
  PAYLOAD_API_KEY_COLLECTION=content-agents
  PAYLOAD_MEDIA_COLLECTION=media
  PROVIDER_SMOKE_TIMEOUT_MS=15000
`
}

function required(name) {
  const value = process.env[name]?.trim()
  if (!value) throw new Error(`${name} is required.`)
  return value
}

function choice(name, allowed) {
  const value = required(name)
  if (!allowed.includes(value)) throw new Error(`${name} must be one of: ${allowed.join(', ')}.`)
  return value
}

function positiveInteger(name, fallback) {
  const raw = process.env[name]?.trim()
  if (!raw) return fallback
  const value = Number(raw)
  if (!Number.isInteger(value) || value <= 0) throw new Error(`${name} must be a positive integer.`)
  return value
}

function serviceURL(name, allowLocalHTTP = false) {
  const raw = required(name)
  const url = new URL(raw)
  const local = url.hostname === 'localhost' || url.hostname === '127.0.0.1'
  if (url.protocol !== 'https:' && !(allowLocalHTTP && local && url.protocol === 'http:')) {
    throw new Error(`${name} must use HTTPS${allowLocalHTTP ? ' or local HTTP' : ''}.`)
  }
  return url.toString().replace(/\/$/, '')
}

function databaseURL() {
  const raw = required('DATABASE_URL')
  const url = new URL(raw)
  if (!['postgres:', 'postgresql:'].includes(url.protocol)) {
    throw new Error('DATABASE_URL must be a Postgres connection string.')
  }
  const username = decodeURIComponent(url.username)
  if (username.startsWith('cli_login_')) {
    throw new Error('DATABASE_URL uses a Supabase CLI temporary role and cannot be runtime evidence.')
  }
  if (/YOUR-PASSWORD|\[[^\]]*PASSWORD[^\]]*\]/iu.test(decodeURIComponent(url.password))) {
    throw new Error('DATABASE_URL still contains a password placeholder.')
  }
  return url
}

function slug(name, fallback) {
  const value = process.env[name]?.trim() || fallback
  if (!/^[a-z0-9][a-z0-9-]*$/u.test(value)) throw new Error(`${name} is not a valid Payload slug.`)
  return value
}

function isObject(value) {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function responseDocument(value) {
  if (!isObject(value)) return null
  if (isObject(value.doc)) return value.doc
  return typeof value.id === 'string' || typeof value.id === 'number' ? value : null
}

function appendCacheBust(rawURL, name, value) {
  const url = new URL(rawURL)
  url.searchParams.set(name, value)
  return url.toString()
}

function sha256(value) {
  return createHash('sha256').update(value).digest('hex')
}

function configuration(includeSecret) {
  const environment = choice('B2B_DEPLOYMENT_ENV', ['preview', 'production'])
  choice('DATABASE_PROVIDER', ['postgres'])
  databaseURL()
  choice('MEDIA_STORAGE_PROVIDER', ['r2'])

  return {
    apiKey: includeSecret ? required('PAYLOAD_CONTENT_API_KEY') : '',
    apiKeyCollection: slug('PAYLOAD_API_KEY_COLLECTION', 'content-agents'),
    baseURL: serviceURL('PAYLOAD_BASE_URL', true),
    bucket: required('R2_PUBLIC_MEDIA_BUCKET'),
    environment,
    mediaCollection: slug('PAYLOAD_MEDIA_COLLECTION', 'media'),
    publicMediaURL: serviceURL('R2_PUBLIC_MEDIA_URL'),
    timeoutMS: positiveInteger('PROVIDER_SMOKE_TIMEOUT_MS', 15_000),
  }
}

async function fetchWithTimeout(url, init, timeoutMS) {
  return fetch(url, { ...init, signal: AbortSignal.timeout(timeoutMS) })
}

async function parseBody(response) {
  const text = await response.text()
  if (!text) return null
  try {
    return JSON.parse(text)
  } catch {
    return text
  }
}

async function payloadRequest(config, route, init = {}, authenticated = true) {
  const headers = new Headers(init.headers)
  headers.set('accept', 'application/json')
  if (authenticated) {
    headers.set('authorization', `${config.apiKeyCollection} API-Key ${config.apiKey}`)
  }
  const response = await fetchWithTimeout(`${config.baseURL}${route}`, { ...init, headers }, config.timeoutMS)
  return { body: await parseBody(response), ok: response.ok, status: response.status }
}

async function requirePayloadJSON(config, route, init = {}, authenticated = true) {
  const response = await payloadRequest(config, route, init, authenticated)
  if (!response.ok) throw new Error(`Payload request ${route} returned HTTP ${response.status}.`)
  return response.body
}

function assertContentContract(contract) {
  if (!isObject(contract) || typeof contract.schemaHash !== 'string' || !isObject(contract.resources)) {
    throw new Error('Content Contract response is missing schemaHash or resources.')
  }
  const media = contract.resources.media
  if (!isObject(media) || !Array.isArray(media.operations)) {
    throw new Error('Content Contract does not expose the media resource.')
  }
  for (const operation of ['get', 'upload', 'delete']) {
    if (!media.operations.includes(operation)) throw new Error(`Content Contract media.${operation} is missing.`)
  }
  return contract.schemaHash
}

async function waitForDeletedObject(config, publicURL, runID) {
  let status = 0
  for (const delayMS of [0, 250, 750]) {
    if (delayMS > 0) await new Promise((resolve) => setTimeout(resolve, delayMS))
    const response = await fetchWithTimeout(
      appendCacheBust(publicURL, 'provider-smoke-delete', `${runID}-${delayMS}`),
      { cache: 'no-store' },
      config.timeoutMS,
    )
    status = response.status
    if (!response.ok) return status
  }
  throw new Error(`Deleted media object is still publicly readable with HTTP ${status}.`)
}

async function run() {
  const dryRun = process.argv.includes('--dry-run')
  const unknownArgs = process.argv.slice(2).filter((argument) => argument !== '--dry-run')
  if (unknownArgs.length > 0) throw new Error(`Unknown arguments: ${unknownArgs.join(', ')}.`)

  const config = configuration(!dryRun)
  if (dryRun) {
    process.stdout.write(`${JSON.stringify({
      database: 'postgres',
      environment: config.environment,
      mediaCollection: config.mediaCollection,
      mode: 'dry-run',
      storage: 'r2',
      validated: true,
    })}\n`)
    return
  }

  const runID = randomUUID()
  const filename = `b2b-provider-smoke-${runID}.png`
  const alt = `B2B provider smoke ${runID}`
  const collectionRoute = `/api/${encodeURIComponent(config.mediaCollection)}`
  let mediaID = null
  let deleted = false
  let failure = null
  let cleanupFailure = null
  let result = null

  try {
    const contract = await requirePayloadJSON(config, '/api/content-contract', {}, false)
    const schemaHash = assertContentContract(contract)
    const form = new FormData()
    form.append('_payload', JSON.stringify({ alt }))
    form.append('file', new Blob([fixtureBytes], { type: 'image/png' }), filename)

    const upload = await requirePayloadJSON(config, `${collectionRoute}?depth=0`, {
      body: form,
      method: 'POST',
    })
    const created = responseDocument(upload)
    if (!created || (typeof created.id !== 'string' && typeof created.id !== 'number')) {
      throw new Error('Payload upload did not return a media document ID.')
    }
    mediaID = String(created.id)

    const readbackValue = await requirePayloadJSON(
      config,
      `${collectionRoute}/${encodeURIComponent(mediaID)}?depth=0`,
    )
    const readback = responseDocument(readbackValue)
    if (!readback || readback.alt !== alt || typeof readback.url !== 'string') {
      throw new Error('Payload media metadata readback mismatch.')
    }
    if (!readback.url.startsWith(`${config.publicMediaURL}/`)) {
      throw new Error('Payload media URL is not owned by R2_PUBLIC_MEDIA_URL.')
    }

    const publicResponse = await fetchWithTimeout(
      appendCacheBust(readback.url, 'provider-smoke', runID),
      { cache: 'no-store' },
      config.timeoutMS,
    )
    if (!publicResponse.ok) throw new Error(`Public media returned HTTP ${publicResponse.status}.`)
    const contentType = publicResponse.headers.get('content-type') || ''
    if (!contentType.toLowerCase().startsWith('image/png')) {
      throw new Error(`Public media returned unexpected content-type ${contentType || '(missing)'}.`)
    }
    const downloaded = Buffer.from(await publicResponse.arrayBuffer())
    if (sha256(downloaded) !== sha256(fixtureBytes)) {
      throw new Error('Public media SHA-256 does not match the uploaded fixture.')
    }

    await requirePayloadJSON(
      config,
      `${collectionRoute}/${encodeURIComponent(mediaID)}?depth=0`,
      { method: 'DELETE' },
    )
    deleted = true
    const metadataAfterDelete = await payloadRequest(
      config,
      `${collectionRoute}/${encodeURIComponent(mediaID)}?depth=0`,
    )
    if (metadataAfterDelete.status !== 404) {
      throw new Error(`Deleted media metadata returned HTTP ${metadataAfterDelete.status}, expected 404.`)
    }
    const deletedObjectStatus = await waitForDeletedObject(config, readback.url, runID)

    result = {
      bucket: config.bucket,
      databaseMetadataReadback: true,
      deletedObjectStatus,
      deleteVerified: true,
      environment: config.environment,
      publicHashVerified: true,
      schemaHash,
      storage: 'cloudflare-r2',
      uploadVerified: true,
    }
  } catch (error) {
    failure = error
  } finally {
    if (mediaID !== null && !deleted) {
      try {
        await requirePayloadJSON(
          config,
          `${collectionRoute}/${encodeURIComponent(mediaID)}?depth=0`,
          { method: 'DELETE' },
        )
      } catch (error) {
        cleanupFailure = error
      }
    }
  }

  if (cleanupFailure) {
    const detail = cleanupFailure instanceof Error ? cleanupFailure.message : 'unknown cleanup failure'
    throw new Error(`Provider smoke cleanup failed: ${detail}`, { cause: failure || cleanupFailure })
  }
  if (failure) throw failure
  process.stdout.write(`${JSON.stringify(result)}\n`)
}

if (process.argv.includes('--help') || process.argv.includes('-h')) {
  process.stdout.write(usage())
} else {
  run().catch((error) => {
    const message = error instanceof Error ? error.message : 'Unknown provider smoke failure.'
    process.stderr.write(`${message}\n`)
    process.exitCode = 1
  })
}
