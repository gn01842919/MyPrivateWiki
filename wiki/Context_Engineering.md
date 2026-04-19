# 上下文工程 (Context Engineering)

**資料來源**: [[第 2 講：上下文工程 (Context Engineering).txt]]

## 什麼是 Context Engineering？
隨著模型能力提升，以前依賴特定句型（「深呼吸再回答」、「一步一步思考」）的 Prompt Engineering 逐漸失效。現在的核心轉為 **Context Engineering**：自動化且精準地管理語言模型的輸入，給予最精確的上下文，讓不改變模型內部參數的條件下，引導出正確的輸出 (即 In-context learning)。

## 長文本帶來的挑戰
1. **Lost in the middle (迷失在中間)**：雖然現代模型 Context Window 很大，但常常只記得開頭與結尾的資訊。
2. **Context rot (腐爛的上下文)**：在一長串廢話或多輪垃圾對話中，即使是簡單的複述任務，模型的準確度也會大幅下降。因此 Context 不能無限擴張，需保持乾淨。

## 三大常規技術招數
1. **選擇 (Selection / Reranking)**：Less is more。挑選最相關的記憶、搜尋結果或少數工具給模型看，不要塞爆。
2. **壓縮 (Compression / Summarization)**：建立長期記憶。呼叫另一個模型定期總結歷史對話，並將瑣碎的紀錄濃縮（例如總結一連串點擊訂票的滑鼠操作為一句話：訂位成功）。
3. **Multi-agent (多代理人)**：任務分工。透過各司其職的 Agent 處理瑣碎任務，最後只向主管 Agent 統整簡潔的回報，能有效控制每個 Agent 的 Context 大小。
