# 縮放點積注意力與多頭自注意力 (Scaled Dot-Product & Multi-Head Attention)

**來源連結**: [[Attention Is All You Need]], [[Transformer]]

## Scaled Dot-Product Attention (縮放點積注意力)
這是一種注意力函數，將 Query、Key 以及 Value 皆視為向量，並計算 Query 與所有 Key 的點積。
1. 將結果除以 $\sqrt{d_k}$ 進行縮放 (以避免點積結果過大導致 Softmax 梯度消失)。
2. 計算 Softmax 後獲得每個 Value 的權重。
公式：$\text{Attention}(Q, K, V) = \text{softmax}(\frac{QK^T}{\sqrt{d_k}})V$

## Multi-Head Attention (多頭注意力)
相較於單獨執行一次高維度的注意力機制，多頭注意力是將 Query, Key, Value 透過不同的線性投影 (Linear Projections) 分成數個低維度的 Head。
- 每個 Head 平行計算出各自的注意力輸出。
- 最後將所有 Head 輸出的結果合併 (Concatenate) 並再次進行線性投影。
- **優勢**: 允許模型在不同位置同時關注來自「不同表徵子空間」的資訊，不會因為平均運算而遺失重要特徵。
