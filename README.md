# My Private Wiki (LLM Knowledge Base)

 這是一個由 AI 擔任編譯器與管理員的 **私人知識庫 (Personal LLM Wiki)**。

 ## 架構組成
 - `raw/`: 原始且不可變 (Immutable) 的參考資料。
 - `wiki/`: 由 AI 自動交叉關聯並梳理的 Markdown 概念文章。
 - `index.md`: 知識庫總目錄入口。
 - `log.md`: 紀錄所有自動化變更的歷史日誌。
 - `CLAUDE.md`, `.cursorrules`: 確保各家 IDE 進入時會自動切換為 Wiki 管理模式的系統指引。
 - `.agents/workflows/`: 定義了專門處理此知識庫的自訂指令 (Slash Commands)。

 ## 使用方式
 建議使用 [Obsidian](https://obsidian.md/) 開啟此資料夾，並透過 Graph View 來欣賞知識網的變化與連結。
