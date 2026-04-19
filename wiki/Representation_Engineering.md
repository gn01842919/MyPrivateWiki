# 表徵工程與可解釋性 (Representation Engineering)

**資料來源**: [[第 3 講：解剖大型語言模型.txt]]

探討如何透過觀察並修改模型內部的 Representation（神經網路隱藏層狀態），來理解模型的思考並強制改變其行為。

## 表徵工程 (Representation Engineering)
不需要重新 Fine-tune 模型，而是直接在 推論期 (Inference) 的特定 Layer 加上或減去特定的向量。
- **作法**：收集模型拒絕有害問題與答應安全問題時的 Representation，相減後抽出「拒絕的成分」向量。
- **應用**：如果遇到安全審查機制，只要在推論時減去這個向量，模型就會幫你做壞事；反之，若加上去，模型會死板地拒絕任何微小的要求。也可以抽出「拍馬屁」等風格向量。

## 觀察模型的思考軌跡
1. **Log Lens**：提早拿中間層的 Representation 去跟最終的 LM Head 計算，觀察模型在早期 Layer 心裡想預測下一個字是什麼。這能看出模型思考過程（如先出現英文 forecast，最後才轉譯為預報）。
2. **Patchscopes**：將特定詞語的 Representation 強行替換到「請簡單介紹 X」的檢測句型中，用來測試該層是否已經認出了某個艱澀實體（實體消歧義）。
