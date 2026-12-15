# Awesome Loop Models · LLM Wiki

这是一个面向 Obsidian 的 Loop Models 论文知识库，内容源自 [Awesome-Loop-Models](https://github.com/huskydoge/Awesome-Loop-Models)。论文页面由可复现流水线从该清单和原始 PDF 生成；问答默认只使用本知识库，并要求给出论文页面和原文页码。

- 论文清单来源：<https://github.com/huskydoge/Awesome-Loop-Models>
- 在线站点：<https://spico197.github.io/loop-wiki/>
- GitHub：<https://github.com/Spico197/loop-wiki>
- 全景综述：[[Reviews/Awesome Loop Models 综述]]

从 [[00 Home]] 开始浏览。维护和查询命令见 `.venv/bin/python -m llmwiki --help`。Obsidian 内可直接使用 Copilot Agent Chat（OpenCode backend）或 `OpenCode: Open Terminal`；拖入 Obsidian 文件作为上下文后，可调用 `/wiki-query`、`/compare-papers`、`/trace-lineage`、`/study-quiz`、`/save-insight`、`/sync-papers` 和 `/wiki-lint`。

OpenCode 由 `scripts/opencode-vault` 启动，只在进程运行时读取本地 `.env`。API Key 不写入 Obsidian 插件配置、Markdown 或日志。当前 OpenCode 的 DeepSeek provider 使用可用的 `deepseek-v4-flash`；卡片生成仍使用 DeepSeek API 的 `deepseek-chat`，复杂关系语义审计使用 `deepseek-reasoner`。

## 可复用 Paper Wiki Skill

[`skills/paper-wiki`](skills/paper-wiki/SKILL.md) 把本 Vault 的方法提炼成面向任意研究方向的可复用 skill，覆盖论文解析、MinerU 适配、重要前后向文献发现、综述写作、增量维护、Obsidian 语法检查和 Quartz/GitHub Pages 发布。它默认不建立 embedding 或向量数据库，并通过 `copilot/skills/paper-wiki` 暴露给 Vault 内的 OpenCode/Copilot Agent。

## 数据职责

- `Sources/PDF/`：原始论文，仅本地保存。
- `.llm-wiki/normalized/`：解析器统一输出，可重建。
- `Papers/`：每篇论文一个页面。
- `.llm-wiki/relations.jsonl`：论文关系的机器真源。
- `.llm-wiki/index.sqlite` 与 `vectors.npy`：可重建检索索引。

`.env`、PDF、解析缓存和向量索引不会提交到 Git。

## 静态站点

网站使用 Quartz 构建，原生支持 Obsidian Wikilink、反向链接、关系图、全文搜索、Callout 与 LaTeX。推送到 `main` 后，GitHub Actions 会自动发布 GitHub Pages。

公开站点不复制本地 PDF。构建脚本会把论文卡片中的本地 PDF 页码链接转换成相应的 arXiv/OpenReview 在线 PDF 链接，因此证据定位仍可点击。

本地预览：

```bash
python3 scripts/prepare-site-content.py
cd site
npm ci
npx quartz plugin install --from-config
npx quartz build --serve
```

发布工作流会在 Quartz 构建后运行 `scripts/make-pretty-urls.py`，为 GitHub Pages 生成目录式 URL 别名，确保论文和综述页面可直接访问、刷新和分享。

## 流水线续跑

- 仅下载并解析，不调用 DeepSeek：`.venv/bin/python -m llmwiki prepare --all --workers 3`
- 从缓存继续生成缺失卡片：`.venv/bin/python -m llmwiki ingest --all --workers 3`
- 只有需要覆盖人工修正时才添加 `--force-cards`；默认会保留已有卡片并重新做确定性证据审计。
