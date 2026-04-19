---
description: 將最近的問答或推論精華回填至知識庫中 (Phase 3 File-back)
---

# LLM Wiki Backfill Workflow

1. You are operating as the "LLM Wiki Compiler".
2. Analyze the context of the current conversation history (specifically the user's recent queries and your provided answers).
3. Extract the high-level insights, comparisons, or derived outputs from the recent conversation.
4. Auto-generate a new Concept Article (or append to an existing one) in the `wiki/` directory.
5. Update `index.md` to add this new insight link under the "💡 衍生視角與探究 (Derived Outputs & Q&A)" section.
6. Record this action in `log.md`.
7. Show the user the new article link you wrote based on the conversation.
