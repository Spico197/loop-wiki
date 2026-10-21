#!/usr/bin/env python3
"""Append thematic navigation for papers not expanded in the review body."""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from llmwiki.catalog import load_records  # noqa: E402
from llmwiki.config import Paths  # noqa: E402


REVIEW = ROOT / "Reviews" / "Awesome Loop Models 综述.md"
START = "<!-- LLMWIKI:CORPUS-COVERAGE:START -->"
END = "<!-- LLMWIKI:CORPUS-COVERAGE:END -->"
PAPER_LINK = re.compile(r"\[\[Papers/([^|\]]+)")

SECTION_NAMES = {
    "foundations/recurrence": "循环计算与自适应步数",
    "foundations/depth-sharing": "跨深度参数共享",
    "foundations/implicit": "隐式层与平衡模型",
    "foundations/algorithmic": "算法执行与迭代处理器",
    "capabilities/efficiency": "参数、数据与计算效率",
    "capabilities/expressivity": "表达能力与推理容量",
    "capabilities/generalization": "长度、难度与组合泛化",
    "architecture/topology": "循环拓扑",
    "architecture/residual-init": "残差、输入注入与初始化",
    "architecture/state-memory": "循环状态与记忆",
    "architecture/sharing": "共享方式与逐步特化",
    "architecture/depth-control": "深度控制与停止",
    "architecture/hybrid": "混合循环架构",
    "training/supervision-optimization": "监督、信用分配与优化",
    "training/post-training": "后训练与强化学习",
    "training/retrofitting": "预训练模型循环化",
    "scaling/compute-optimal": "Compute-optimal scaling",
    "scaling/test-time": "测试时扩展",
    "systems/quantization-edge": "量化与边缘部署",
    "systems/kv-memory": "KV cache 与内存",
    "systems/batching-parallel": "批处理、调度与并行",
    "understanding/why": "循环为何有效",
    "understanding/interpretability": "机制解释",
    "understanding/failure-modes": "失败模式与负结果",
    "applications/language-speech-multimodal": "语言、语音与多模态",
    "applications/vision": "视觉识别、恢复与生成",
    "applications/flow-3d": "光流、立体与三维",
    "applications/graphs-science": "图、结构数据与科学建模",
    "applications/embodied-other": "具身智能与其他任务",
    "open-problems/diffusion": "与 diffusion 的统一",
    "open-problems/depth-into-time": "把深度折叠进时间",
    "open-problems/monitorability-safety": "可监控性与安全",
}


def citation(authors: list[str], year: int) -> str:
    if not authors:
        return str(year)
    family = authors[0].split()[-1]
    return f"{family} ({year})" if len(authors) == 1 else f"{family} et al. ({year})"


def main() -> None:
    text = REVIEW.read_text()
    if START not in text or END not in text:
        raise RuntimeError("Review coverage markers are missing")
    before, remainder = text.split(START, 1)
    _, after = remainder.split(END, 1)
    already_linked = set(PAPER_LINK.findall(before + after))
    missing = [record for record in load_records(Paths()) if record.paper_id not in already_linked]
    grouped = defaultdict(list)
    for record in missing:
        section = record.survey_sections[0] if record.survey_sections else "other"
        grouped[section].append(record)

    lines = [
        START,
        "## 附录：正文未逐篇展开的文献导航",
        "",
        "本附录只承担完整覆盖与跳转，不替代上文的综合论证。论文按主要研究问题归组；横跨多个方向的工作只在主要方向出现一次。",
        "",
    ]
    for section in sorted(grouped):
        lines += [f"### {SECTION_NAMES.get(section, section)}", ""]
        items = sorted(grouped[section], key=lambda item: (item.year, item.paper_id))
        for offset in range(0, len(items), 4):
            chunk = items[offset : offset + 4]
            rendered = [
                f"[[Papers/{item.paper_id}|{item.title}]]（{citation(item.authors, item.year)}）"
                for item in chunk
            ]
            lines.append("- " + "；".join(rendered) + "。")
        lines.append("")
    lines.append(END)
    REVIEW.write_text(before.rstrip() + "\n\n" + "\n".join(lines) + after)
    print(f"Review navigation added {len(missing)} previously unlinked papers.")


if __name__ == "__main__":
    main()
