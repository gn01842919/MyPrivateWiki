# Transformer 模型

**來源連結**: [[Attention Is All You Need]]

## 定義
Transformer 是一種完全基於注意力機制 (Attention mechanisms) 建構的簡單網路架構，它徹底捨棄了傳統的遞迴 (Recurrence, RNN) 與卷積 (Convolution, CNN) 網路。

## 核心特徵
- **高度平行化**: 因為不依賴序列中上一個隱藏狀態 (Hidden state) 的計算結果，Transformer 可以高度平行化處理訓練資料，大幅減少訓練時間。
- **架構**: 採用 Encoder-Decoder 結構。
  - **Encoder (編碼器)**: 由多層完全相同的層堆疊而成，每層包含 Multi-Head Self-Attention 與簡單的 Feed-Forward Network。
  - **Decoder (解碼器)**: 同樣由多層堆疊，但在 Encoder-Decoder Attention 中，解碼器會利用 Masking 防止當前位置去關注未來的輸出。

## 相關概念
- [[Self-Attention]] (自注意力機制)
- [[Positional Encoding]] (位置編碼)
