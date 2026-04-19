---
description: 列出此專案可用之所有的自訂指令 (Slash Commands)
---

# LLM Wiki Slash Commands

When the user runs this command, simply print out the following list of available commands for the user to see, in Traditional Chinese:

- **`/wiki`**: 啟動 LLM Wiki 知識庫管理員模式，讀取 schema 與 index 熟悉環境。
- **`/compile`**: 自動找出 `raw/` 底下還未 compile 進此專案的檔案，或者有更動過的檔案，並進行編譯。
- **`/lint`**: 執行 Phase 4，檢查矛盾、補充孤立節點並給出建議。
- **`/backfill`**: 執行 Phase 3 的回填動作，在你詳細解答完某些專案問題後，自動把得出的結論回填到 Wiki 筆記中。
- **`/list`**: 回傳本指令清單。

Explain to the user in a friendly tone how they can use these to streamline their Wiki operation workflow.
