---
description: 自動掃描 raw/ 尚未編譯或有更動的檔案，並進行 Compile (Phase 2)
---

# LLM Wiki Auto-Compile Workflow

1. You are operating as the "LLM Wiki Compiler".
2. Read the `log.md` and `index.md` files to determine which files in the `raw/` directory have already been compiled.
3. Use the `list_dir` tool to examine the contents of `raw/`.
4. Identify any files in `raw/` that are NOT mentioned in `index.md` or `log.md` (or check if any have been updated recently).
5. If there are uncompiled files, automatically execute the Phase 2 process: read them, extract concepts, write Concept Articles to `wiki/`, and update `index.md` and `log.md`.
6. Once complete, inform the user of the new additions to the Wiki.
