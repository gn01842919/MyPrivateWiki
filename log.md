# Wiki 系統操作日誌

用來記錄 AI 助手對知識庫所做的任何變動，採 Append-only（僅新增）模式。
日誌格式：`## [YYYY-MM-DD] action | Description`

## [2026-04-19] init | 初始化 LLM Wiki 結構
## [2026-04-19] compile | 批次處理 `raw/` 內的 4 份原始文件（包含 Attention 以及 3 篇 AI 原理逐字稿），建立了 5 篇重點概念文章並更新 Index。
## [2026-04-19] query | 執行 Phase 3 Query: 分析 Token, Attention, 網路架構與文字接龍特性對使用者體驗的實際影響，並將實用結論回填為 `AI_Mechanics_Impact_On_UX.md`。
