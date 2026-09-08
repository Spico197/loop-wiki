# Publishing an Obsidian Vault

## Generator choice

Prefer Quartz when Wikilinks, backlinks, callouts, graph navigation, LaTeX, and Obsidian-oriented Markdown must survive. MkDocs Material is a good alternative for a documentation-style site with simpler navigation but usually needs link/callout conversion. Choose based on a small representative build, not feature lists alone.

## Publish a sanitized derivative

The working Vault is not the deployment input. A preparation script should copy only public directories/files into a temporary content tree and:

- exclude `.env`, credentials, raw PDFs, parser/OCR output, caches, indexes, private notes, Obsidian workspace/session state, and chat logs;
- rewrite local `[[Sources/PDF/id.pdf#page=N|p.N]]` evidence to `https://arxiv.org/pdf/<id>#page=N` or the corresponding OpenReview/publisher PDF;
- preserve public assets and verify every copied Wikilink target;
- assert the expected number of paper pages and fail closed on unresolved local PDF links;
- scan the publish tree for secrets before upload.

Do not copy the entire Vault and try to delete sensitive files afterward.

## Quartz project sites

For `https://USER.github.io/REPO/`, configure the base URL as `USER.github.io/REPO`. Keep source Vault paths stable and generate Quartz content during CI.

Quartz versions may use Git-aware globbing. If the generated content path is ignored by the repository's `.gitignore`, a build can silently find zero Markdown files. Avoid this by generating content under the runner's temporary directory and passing it explicitly with `-d`, or by using a tested Quartz configuration that does not apply Git ignore rules to the generated input. Always assert the parsed/built paper count.

Some static artifact deployments do not resolve Quartz's `page.html` file from a clean `/page` link. Test deep URLs on the real host. If necessary, post-process each non-index `page.html` to also create `page/index.html`, or use a supported pretty-URL option. A homepage-only HTTP 200 is not deployment success.

## GitHub Actions shape

A deployment workflow should:

1. check out with enough history for optional Git dates;
2. install the pinned Node/Quartz dependencies;
3. prepare sanitized content;
4. build into a clean output directory;
5. assert paper count, unresolved-link count, and secret scan;
6. add clean-URL aliases if the deployed host requires them;
7. upload with `actions/upload-pages-artifact`;
8. deploy with `actions/deploy-pages` using `pages: write` and `id-token: write`.

Pin the Quartz version/commit and keep its license. Do not commit `node_modules`, generated content, or static output.

## Required live checks

After deployment, verify with direct HTTP requests and a browser:

- homepage and a Unicode path;
- one paper deep link opened in a fresh tab and refreshed;
- the main review and an internal paper link;
- search results and a result click;
- backlinks and graph assets;
- a wide table, formula, callout, dark mode, and mobile viewport;
- one rewritten evidence link to the correct public PDF page;
- 404 behavior and site base path.

Only report publication complete after the workflow succeeds and representative live deep links return 200.

