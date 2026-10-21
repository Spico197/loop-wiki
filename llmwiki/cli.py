from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Iterable, List, Optional, Sequence

from .api import DeepSeekClient, JinaClient
from .cards import (
    generate_card,
    render_card,
    repair_evidence_quotes,
    validate_card_shape,
    verify_evidence,
    write_card_data,
)
from .catalog import (
    PaperRecord,
    catalog_change_plan,
    load_records,
    sync_catalog,
    write_catalog_manifest,
)
from .config import Paths, ensure_dirs, load_config, require_secret
from .download import download_pdf
from .index import build_index, format_query_results, query_index
from .lint import lint_wiki
from .parsers import parse_with_fallback
from .relations import build_relations, generate_topic_pages


def _append_log(paths: Paths, operation: str, detail: str) -> None:
    path = paths.root / "Logs" / "Ingest Log.md"
    timestamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    with path.open("a") as handle:
        handle.write(f"\n## [{timestamp}] {operation}\n\n{detail}\n")


def _record_failure(paths: Paths, paper_id: str, stage: str, exc: Exception) -> None:
    payload = {
        "timestamp": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "paper_id": paper_id,
        "stage": stage,
        "error_type": type(exc).__name__,
        "error": str(exc)[:1000],
    }
    with (paths.system / "failures.jsonl").open("a") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + "\n")


def _clients(paths: Paths, config: dict):
    deepseek = DeepSeekClient(
        require_secret("DEEPSEEK_API_KEY"), config["deepseek"]["base_url"], paths.cache
    )
    jina = JinaClient(
        require_secret("JINA_API_KEY"), config["jina"]["base_url"], paths.cache
    )
    return deepseek, jina


def _ensure_catalog(paths: Paths, config: dict) -> str:
    commit = config.get("source_commit")
    if not (paths.catalog / ".git").exists():
        return sync_catalog(paths, config["source_repo"], commit)
    return os.popen(f"git -C '{paths.catalog}' rev-parse HEAD").read().strip()


def command_catalog(args, paths: Paths, config: dict) -> int:
    commit = sync_catalog(
        paths,
        config["source_repo"],
        None if args.latest else config.get("source_commit"),
        dry_run=args.dry_run,
    )
    if args.dry_run:
        print(json.dumps({"remote_head": commit}, ensure_ascii=False))
        return 0
    records = load_records(paths)
    write_catalog_manifest(paths, records, commit)
    print(json.dumps({"commit": commit, "papers": len(records)}, ensure_ascii=False))
    return 0


def _selected_records(args, paths: Paths, config: dict) -> List[PaperRecord]:
    if args.pilot:
        return load_records(paths, config["pilot_ids"])
    if args.ids:
        ids = [x.strip() for x in args.ids.split(",") if x.strip()]
        return load_records(paths, ids)
    if args.all:
        return load_records(paths)
    raise RuntimeError("Choose --pilot, --all, or --ids")


def command_ingest(args, paths: Paths, config: dict) -> int:
    commit = _ensure_catalog(paths, config)
    all_records = load_records(paths)
    write_catalog_manifest(paths, all_records, commit)
    records = _selected_records(args, paths, config)
    deepseek = DeepSeekClient(
        require_secret("DEEPSEEK_API_KEY"), config["deepseek"]["base_url"], paths.cache
    )
    mineru_key = os.getenv("MINERU_API_KEY") if not args.local_parser else None
    successes, failures = [], []

    def process(record: PaperRecord):
        stage = "download"
        try:
            pdf = download_pdf(record, paths)
            stage = "parse"
            document = parse_with_fallback(record, pdf, paths, mineru_key)
            stage = "card"
            card_path = paths.system / "cards" / f"{record.paper_id}.json"
            if card_path.exists() and not args.force_cards:
                card = json.loads(card_path.read_text())
                repair_evidence_quotes(card, document)
                issues = validate_card_shape(card, record) + verify_evidence(card, document)
                card["audit_issues"] = sorted(set(issues))
            else:
                card, issues = generate_card(
                    record,
                    document,
                    all_records,
                    deepseek,
                    config["deepseek"]["card_model"],
                )
            markdown = render_card(record, card, commit)
            write_card_data(paths, record, card, markdown)
            return record.paper_id, document["parser"]["name"], len(issues), None
        except Exception as exc:
            _record_failure(paths, record.paper_id, stage, exc)
            return record.paper_id, stage, 0, exc

    workers = max(1, min(int(args.workers), len(records)))
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {executor.submit(process, record): record for record in records}
        completed = 0
        for future in as_completed(future_map):
            record = future_map[future]
            completed += 1
            paper_id, detail, issue_count, error = future.result()
            if error is None:
                successes.append(paper_id)
                print(
                    f"[{completed}/{len(records)}] ok {paper_id} parser={detail} audit_issues={issue_count}",
                    flush=True,
                )
            else:
                failures.append(paper_id)
                print(
                    f"[{completed}/{len(records)}] failed {paper_id} at {detail}: "
                    f"{type(error).__name__}: {error}",
                    file=sys.stderr,
                    flush=True,
                )
                if args.fail_fast:
                    for pending in future_map:
                        pending.cancel()
                    raise error
    generate_topic_pages(paths, all_records)
    _append_log(
        paths,
        "ingest",
        f"成功：{len(successes)}；失败：{len(failures)}。\n\n成功 ID：{', '.join(sorted(successes))}\n\n失败 ID：{', '.join(sorted(failures)) or '无'}",
    )
    print(json.dumps({"success": sorted(successes), "failed": sorted(failures)}, ensure_ascii=False))
    return 1 if failures else 0


def command_prepare(args, paths: Paths, config: dict) -> int:
    """Download and normalize sources without invoking the card model."""
    commit = _ensure_catalog(paths, config)
    all_records = load_records(paths)
    write_catalog_manifest(paths, all_records, commit)
    records = _selected_records(args, paths, config)
    mineru_key = os.getenv("MINERU_API_KEY") if not args.local_parser else None
    successes, failures = [], []

    def process(record: PaperRecord):
        stage = "download"
        try:
            pdf = download_pdf(record, paths)
            stage = "parse"
            document = parse_with_fallback(record, pdf, paths, mineru_key)
            return record.paper_id, document["parser"]["name"], None
        except Exception as exc:
            _record_failure(paths, record.paper_id, stage, exc)
            return record.paper_id, stage, exc

    workers = max(1, min(int(args.workers), len(records)))
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {executor.submit(process, record): record for record in records}
        completed = 0
        for future in as_completed(future_map):
            completed += 1
            paper_id, detail, error = future.result()
            if error is None:
                successes.append(paper_id)
                print(
                    f"[{completed}/{len(records)}] ok {paper_id} parser={detail}",
                    flush=True,
                )
            else:
                failures.append(paper_id)
                print(
                    f"[{completed}/{len(records)}] failed {paper_id} at {detail}: "
                    f"{type(error).__name__}: {error}",
                    file=sys.stderr,
                    flush=True,
                )
                if args.fail_fast:
                    for pending in future_map:
                        pending.cancel()
                    raise error
    _append_log(
        paths,
        "prepare",
        f"成功：{len(successes)}；失败：{len(failures)}。\n\n成功 ID：{', '.join(sorted(successes))}\n\n失败 ID：{', '.join(sorted(failures)) or '无'}",
    )
    print(json.dumps({"success": sorted(successes), "failed": sorted(failures)}, ensure_ascii=False))
    return 1 if failures else 0


def command_index(args, paths: Paths, config: dict) -> int:
    jina = JinaClient(
        require_secret("JINA_API_KEY"), config["jina"]["base_url"], paths.cache
    )
    count = build_index(
        paths,
        jina,
        config["jina"]["embedding_model"],
        int(config["jina"]["dimensions"]),
        int(config["jina"]["batch_size"]),
    )
    print(json.dumps({"chunks": count}, ensure_ascii=False))
    return 0


def command_query(args, paths: Paths, config: dict) -> int:
    jina = JinaClient(
        require_secret("JINA_API_KEY"), config["jina"]["base_url"], paths.cache
    )
    results = query_index(
        paths,
        jina,
        args.question,
        config["jina"]["embedding_model"],
        int(config["jina"]["dimensions"]),
        config["jina"]["reranker_model"],
        int(config["retrieval"]["answer_evidence_limit"]),
    )
    print(json.dumps(results, ensure_ascii=False, indent=2) if args.json else format_query_results(results))
    return 0


def command_relations(args, paths: Paths, config: dict) -> int:
    records = load_records(paths)
    deepseek = DeepSeekClient(
        require_secret("DEEPSEEK_API_KEY"), config["deepseek"]["base_url"], paths.cache
    )
    relations = build_relations(
        paths,
        records,
        deepseek,
        config["deepseek"]["relation_model"],
        float(config["relation_auto_threshold"]),
        config["deepseek"]["reasoning_model"],
    )
    accepted = sum(1 for x in relations if x["status"] == "accepted")
    print(json.dumps({"relations": len(relations), "accepted": accepted}, ensure_ascii=False))
    return 0


def _replace_marker(text: str, name: str, content: str) -> str:
    pattern = re.compile(rf"<!-- LLMWIKI:{name}:START -->.*?<!-- LLMWIKI:{name}:END -->", re.S)
    replacement = f"<!-- LLMWIKI:{name}:START -->\n{content}\n<!-- LLMWIKI:{name}:END -->"
    return pattern.sub(lambda _match: replacement, text)


def command_dashboard(args, paths: Paths, config: dict) -> int:
    records = load_records(paths) if (paths.catalog / "papers").exists() else []
    notes = list(paths.papers.glob("*.md"))
    pdfs = list(paths.pdfs.glob("*.pdf"))
    relations = []
    if paths.relations.exists():
        relations = [json.loads(x) for x in paths.relations.read_text().splitlines() if x.strip()]
    status = (
        f"- 目录论文：{len(records)}\n"
        f"- 已生成卡片：{len(notes)}\n"
        f"- 已保存 PDF：{len(pdfs)}\n"
        f"- 已接受关系：{sum(1 for x in relations if x.get('status') == 'accepted')}\n"
        f"- 待审核关系：{sum(1 for x in relations if x.get('status') == 'pending')}\n"
        f"- 更新时间：{dt.datetime.now().astimezone().isoformat(timespec='minutes')}"
    )
    home = paths.root / "00 Home.md"
    home.write_text(_replace_marker(home.read_text(), "STATUS", status))
    print(status)
    return 0


def command_lint(args, paths: Paths, config: dict) -> int:
    records = load_records(paths)
    if not args.all:
        records = [r for r in records if (paths.papers / f"{r.paper_id}.md").exists()]
    issues = lint_wiki(paths, records)
    if issues:
        print("\n".join(f"- {x}" for x in issues))
        return 1
    print(f"Wiki lint passed for {len(records)} paper notes.")
    return 0


def command_sync(args, paths: Paths, config: dict) -> int:
    old_records = {r.paper_id for r in load_records(paths)} if (paths.catalog / "papers").exists() else set()
    remote = sync_catalog(paths, config["source_repo"], dry_run=True)
    current = _ensure_catalog(paths, config)
    if (paths.catalog / ".git").exists():
        subprocess.run(["git", "fetch", "origin", "main"], cwd=paths.catalog, check=True)
    plan = catalog_change_plan(paths, current, remote)
    if args.dry_run:
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return 0
    sync_catalog(paths, config["source_repo"], None)
    new_records = load_records(paths)
    added = sorted({r.paper_id for r in new_records} - old_records)
    write_catalog_manifest(paths, new_records, remote)
    config_path = paths.root / "config" / "wiki.yaml"
    config_text = re.sub(
        r"(?m)^source_commit:\s*\S+\s*$",
        f"source_commit: {remote}",
        config_path.read_text(),
    )
    config_path.write_text(config_text)
    print(json.dumps({"updated_to": remote, "added": added, "plan": plan}, ensure_ascii=False))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="llmwiki")
    sub = parser.add_subparsers(dest="command", required=True)
    catalog = sub.add_parser("catalog", help="Clone or inspect the source catalog")
    catalog.add_argument("--latest", action="store_true")
    catalog.add_argument("--dry-run", action="store_true")
    ingest = sub.add_parser("ingest", help="Download, parse and generate paper cards")
    selection = ingest.add_mutually_exclusive_group(required=True)
    selection.add_argument("--pilot", action="store_true")
    selection.add_argument("--all", action="store_true")
    selection.add_argument("--ids")
    ingest.add_argument("--local-parser", action="store_true", help="Skip MinerU and use PyMuPDF")
    ingest.add_argument(
        "--force-cards",
        action="store_true",
        help="Regenerate existing card JSON instead of preserving audited/manual fixes",
    )
    ingest.add_argument("--fail-fast", action="store_true")
    ingest.add_argument("--workers", type=int, default=3, help="Bounded concurrent paper workers")
    prepare = sub.add_parser(
        "prepare", help="Download PDFs and normalize them without calling DeepSeek"
    )
    prepare_selection = prepare.add_mutually_exclusive_group(required=True)
    prepare_selection.add_argument("--pilot", action="store_true")
    prepare_selection.add_argument("--all", action="store_true")
    prepare_selection.add_argument("--ids")
    prepare.add_argument("--local-parser", action="store_true", help="Skip MinerU and use PyMuPDF")
    prepare.add_argument("--fail-fast", action="store_true")
    prepare.add_argument("--workers", type=int, default=3, help="Bounded concurrent paper workers")
    sub.add_parser("index", help="Rebuild FTS and Jina vector indexes")
    query = sub.add_parser("query", help="Retrieve closed-corpus evidence")
    query.add_argument("question")
    query.add_argument("--json", action="store_true")
    sub.add_parser("relations", help="Discover and render evidence-backed relations")
    sub.add_parser("dashboard", help="Refresh Home status")
    lint = sub.add_parser("lint", help="Validate wiki invariants")
    lint.add_argument("--all", action="store_true", help="Require all catalog papers")
    sync = sub.add_parser("sync", help="Check or fetch catalog updates")
    sync.add_argument("--dry-run", action="store_true")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    paths = Paths()
    ensure_dirs(paths)
    config = load_config(paths)
    parser = build_parser()
    args = parser.parse_args(argv)
    commands = {
        "catalog": command_catalog,
        "ingest": command_ingest,
        "prepare": command_prepare,
        "index": command_index,
        "query": command_query,
        "relations": command_relations,
        "dashboard": command_dashboard,
        "lint": command_lint,
        "sync": command_sync,
    }
    return commands[args.command](args, paths, config)


if __name__ == "__main__":
    raise SystemExit(main())
