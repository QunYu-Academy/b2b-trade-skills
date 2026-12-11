"""Validate source-to-demand coverage and project the adopted C workbench. No CMS writes."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

from page_confirmation import read_handoff
from plan_records import Row, index, obj, records, require, strings, text
from revisions import normalized_url, read_revisions
from seo_project import INDEX, local_file, local_path


def relation(a: list[str], b: list[str]) -> str:
    if not a:
        return "only_b"
    if not b:
        return "only_a"
    if len(a) == 1:
        return "one_to_one" if len(b) == 1 else "one_to_many"
    return "many_to_one" if len(b) == 1 else "many_to_many"


def same_site(value: str, site: str) -> bool:
    for part in (site, value):
        if re.search(r"%(?:2e|2f|5c|25)", part, re.I) or ".." in urlsplit(part).path.split("/"):
            return False
    base, url = urlsplit(normalized_url(site)), urlsplit(normalized_url(value))
    return (base.scheme, base.netloc) == (url.scheme, url.netloc) and (
        url.path.rstrip("/") + "/").startswith(base.path.rstrip("/") + "/")


def bind_needs(group: Row, final: list[str], right: list[str]) -> dict[str, list[str]]:
    """A branch can have many final pages. Each local task has one main destination."""
    if "needs_by_page" not in group:
        require(len(final) < 2 or not right, "多个 C 页须用 needs_by_page 逐页分配 B，不能整组铺词")
        return {pid: right for pid in final}
    bindings = obj(group["needs_by_page"])
    require(bindings.keys() == set(final), "needs_by_page 必须逐一列出本组 C 页")
    result = {pid: strings(bindings, pid) for pid in final}
    assigned = [bid for ids in result.values() for bid in ids]
    require(sorted(assigned) == sorted(right), "每项 B 需求只能归属一个主要 C 页，请核对遗漏或重复")
    return result


def merge(a: Row, b: Row, links: Row, c: Row) -> Row:
    require(a.get("schema") == "b2b-translation/1" and a.get("ready") is True, "先完成 A 的全量翻译与核验")
    project = obj(c["project"])
    for other in (obj(a["project"]), obj(b["project"])):
        require(all(text(project, k) == text(other, k) for k in ("market", "language", "mode"))
                and normalized_url(text(project, "site_url")) == normalized_url(text(other, "site_url")),
                "A、B 和 C 的市场、语言、模式或站点不一致")
    require(text(links, "revision_id") == text(c, "revision_id"), "对照表与 C 版本不一致")
    require(text(links, "inventory_sha256") == text(a, "inventory_sha256"), "请核对本轮翻译来源")
    preview = text(obj(a["project"]), "preview_url")
    items = records(a, "items")
    index(items)
    require(all(r.get("status") in {"checked", "hold"} for r in items)
            and any(r.get("kind") == "shared" and r.get("status") == "checked" for r in items),
            "A 缺少公共内容或仍有未核项")
    source = index([r for r in items if r.get("kind") == "page" and r["status"] == "checked"])
    require(bool(source), "A 没有可用页面")
    need = index(records(b, "pages"))
    for entry in need.values():
        text(entry, "intent")
        text(entry, "evidence")
    pages = index(records(c, "pages"))
    require(bool(pages), "C 没有页面")
    origins: set[str] = set()
    for item in source.values():
        require(same_site(text(item, "url"), preview), "A 预览地址与项目不符")
        record = text(item, "record")
        require(record not in origins, "A 记录重复")
        origins.add(record)
    groups: list[Row] = []
    decisions: list[Row] = []
    used: dict[str, set[str]] = {key: set() for key in "abc"}
    addresses: set[str] = set()
    for group in records(links, "groups"):
        left, right, final = (strings(group, key) for key in "abc")
        require(bool(left or right), "空关系组")
        for key, ids, available in (("a", left, source), ("b", right, need), ("c", final, pages)):
            require(set(ids) <= available.keys() and not used[key].intersection(ids),
                    f"{key.upper()} 未知或重复页号 {ids}")
            used[key].update(ids)
        reuse = obj(group.get("reuse", {}))
        require(set(reuse) <= set(final) and all(isinstance(v, str) and v in left for v in reuse.values())
                and len(set(reuse.values())) == len(reuse), "一条 A 记录只能复用到一个目标页")
        require(not left or not final or bool(reuse) or bool(group.get("replace_reason")),
                "已有译页，请指出复用记录或填写 replace_reason")
        reason = text(group, "reason")
        bindings = bind_needs(group, final, right)
        groups.append({"sources": [source[i] for i in left], "needs": [need[i] for i in right],
                       "relation": relation(left, right), "a": left, "b": right, "c": final,
                       "needs_by_page": bindings, "reason": reason, "reuse": reuse, "replace_reason": group.get("replace_reason", ""),
                       "unassigned_records": [i for i in left if i not in reuse.values()]})
        for key in final:
            page = pages[key]
            url = normalized_url(text(page, "url"))
            require(same_site(url, text(project, "site_url")) and url not in addresses, "C 目标站外或重复网址")
            addresses.add(url)
            build = page["decision"] == "build"
            prior = source[str(reuse[key])] if key in reuse else {}
            require(bool(prior) or page.get("page_action") not in {"reuse", "revise"},
                    f"{key} 是已有页，须核对并绑定目标记录")
            require(not prior or page.get("page_action") != "new",
                    f"{key} 已绑定译页，核实后改用 reuse 或 revise，避免重建")
            seo = page.get("seo_eligible") is True and page.get("seo_decision") == "requested"
            require(bool(prior) or build or not seo, "SEO 已选但记录未映射，请核实目标页")
            action = ("update" if prior else "create") if build else ("keep" if prior else "defer")
            decisions.append({"id": key, "url": text(page, "url"), "parent_id": page.get("parent_id", ""),
                              "action": action, "reason": reason, "a_id": prior.get("id", ""),
                              "source_url": prior.get("source_url", ""), "page_action": page.get("page_action", ""),
                              "record": prior.get("record", ""), "preview": prior.get("url", ""),
                              "b": bindings[key], "local_demand": [need[i] for i in bindings[key]],
                              "primary_keyword": page.get("primary_keyword", ""),
                              "assigned_keyword_ids": page.get("assigned_keyword_ids", []),
                              "module_ids": page.get("module_ids", []), "boundary": page.get("boundary", ""),
                              "comparable_urls": page.get("comparable_urls", []),
                              "seo_eligible": seo, "decision": text(page, "decision"),
                              "seo_decision": text(page, "seo_decision"),
                              "decision_version": page.get("decision_version"), "seo_version": page.get("seo_version")})
    for key, sheet in (("a", source), ("b", need), ("c", pages)):
        require(used[key] == sheet.keys(), f"{key.upper()} 有遗漏 {sorted(sheet.keys() - used[key])}")
    return {"schema": "b2b-fusion/1", "project": project, "revision_id": c["revision_id"],
            "inventory_sha256": a["inventory_sha256"], "groups": groups, "pages": decisions,
            "held": [r for r in items if r["status"] == "hold"],
            "build": [r["id"] for r in decisions if r["decision"] == "build"],
            "seo": [r["id"] for r in decisions if r["seo_eligible"]],
            "waiting": [r["id"] for r in decisions if r["seo_decision"] == "requested" and not r["seo_eligible"]],
            "note": "仅为采用版的差异预览。未复用记录保留原状，写入前重读勾选与目标站。无删除、发布或 SEO 完成授权。"}


def comparison(report: Row, path: Path) -> None:
    """A review sheet for people. Never used as an executable schedule."""
    labels = {"reuse": "复用", "revise": "调整原页", "new": "拟新增"}
    pages = index(records(report, "pages"))
    with path.open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["只读核对 · 版本", "英文来源 → 译站记录与预览", "当地需求及依据", "目标页", "目标网址",
                         "主词", "页面处理", "建页选择", "SEO 排期", "理由"])
        def emit(*cells: object) -> None:
            values = [str(cell) for cell in cells]
            writer.writerow(["'" + v if v.lstrip().startswith(("=", "+", "-", "@")) else v for v in values])

        for group in records(report, "groups"):
            sources = index(records(group, "sources"))
            for key in [*strings(group, "c"), ""]:
                row = pages[key] if key else {}
                left = [str(row["a_id"])] if row.get("a_id") else [] if key else strings(group, "unassigned_records")
                needs = records(row, "local_demand") if key else [] if group["c"] else records(group, "needs")
                if not key and not left and not needs:
                    continue
                origin = " | ".join(f"{i} {sources[i].get('source_url', '')} → {sources[i]['record']} {sources[i]['url']}"
                                    for i in left)
                tasks = " | ".join(f"{r['id']} {r['intent']}（{r['evidence']}）" for r in needs)
                emit(report["revision_id"], origin, tasks, key, row.get("url", ""), row.get("primary_keyword", ""),
                     labels.get(str(row.get("page_action")), "核实旧记录或暂缓"),
                     {"build": "要建", "skip": "不建", "pending": "待定"}.get(str(row.get("decision")), "—"),
                     "安排优化" if row.get("seo_decision") == "requested" else "暂不安排",
                     group["reason"])
        for item in records(report, "held"):
            emit(report["revision_id"], str(item["id"]) + " " + str(item.get("source_url", "")),
                 "", "", "", "", "翻译暂缓", "—", "—", item.get("reason", ""))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("a", "b", "links", "workbench", "out"):
        parser.add_argument("--" + arg, required=True)
    parser.add_argument("--preview", action="store_true", help="导出草案或采用版的中文核对表，不生成执行文件")
    args = parser.parse_args()
    root = Path.cwd().resolve()
    try:
        folder = local_path(root, args.workbench)
        revisions = read_revisions(root, local_file(root, "AGENTS.md").read_text(encoding="utf-8-sig"))
        registration = revisions.get(folder / INDEX)
        roles = {"draft", "adopted"} if args.preview else {"adopted"}
        require(registration is not None and registration[0] in roles,
                "请指定已登记的草案或采用版" if args.preview else "请指定本项目已采用的 C 工作台")
        inputs = [local_file(root, path) for path in (args.a, args.b, args.links)]
        raw = [p.read_bytes() for p in inputs]
        a, b, links = [obj(json.loads(content)) for content in raw]
        report = merge(a, b, links, read_handoff(folder))
        report["workbench"] = folder.relative_to(root).as_posix()
        if args.preview:
            require(args.out.lower().endswith(".csv"), "只读核对表使用 .csv")
            comparison(report, local_path(root, args.out))
            print("只读核对表", args.out, "版本", report["revision_id"], "未采用、未执行任何变更")
            return 0
        report["inputs"] = [{"path": p.relative_to(root).as_posix(), "sha256": hashlib.sha256(data).hexdigest()}
                            for p, data in zip(inputs, raw, strict=True)]
        with local_path(root, args.out).open("x", encoding="utf-8") as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        print("C", report["revision_id"], "建页或改结构", report["build"], "SEO 排期", report["seo"], "等建页确认", report["waiting"])
        return 0
    except (OSError, KeyError, ValueError, TypeError) as exc:
        print(f"无法交接：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
