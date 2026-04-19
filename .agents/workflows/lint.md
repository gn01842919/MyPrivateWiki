---
description: 執行知識庫維護掃描與檢視 (Phase 4: Lint)
---

# LLM Wiki Lint Workflow

1. You are operating as the "LLM Wiki Linting Agent".
2. **Scan**: Run the `list_dir` tool on `wiki/` and `view_file` to read the files.
3. Check for contradictions or out-of-date information between articles.
4. Check for orphan pages (pages that have no inbound links or no outbound links).
5. Suggest related web searches or new concept articles to connect loose concepts.
6. Summarize your findings to the user and suggest specific updates to the wiki structure.
7. Make sure to log the action in `log.md` afterwards.
