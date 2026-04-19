# 解剖大型語言模型 (LLM Architecture)

**資料來源**: [[第 3 講：解剖大型語言模型.txt]]

從輸入到輸出的深度學習過程分為以下幾個核心關卡：

## 1. Tokenization 與 Embedding Table
輸入的文字切分成 Token ID，並查表進入「Embedding Table」（矩陣），轉換成高維度的 Token Embedding（文字的初始詞向量）。語意相近的詞（如 iPhone, Apple）在空間中會有相近的向量位置。

## 2. Contextualized Embedding (多層神經網絡)
輸入進入包含 Transformer 注意力機制的深層 Layer。模型會綜合詞彙以及其上下文資訊，產生新的向量，稱為 Contextualized Embedding (或 Hidden / Latent Representation)。隨著曾數越深，相同的詞（如吃的水果 Apple vs 蘋果電腦 Apple）的向量會因上下文理解而逐漸分離。

## 3. Unembedding 與 LM Head
通過所有深層網路後，最後輸出的 Representation 會乘上「LM Head」矩陣，被投影轉換回 Vocabulary Size 的一維分數向量 (logits)。(在許多模型中 LM Head 就是初期的 Embedding Table 的轉置)。

## 4. Softmax 與 Temperature
將 Logits 分數取 Exponential 並標準化為 0~1 的機率分佈 (Softmax 操作)。在做 Softmax 前，可以調整除以 Temperature ($T$)。$T$ 越大機率越扁平（更有創意）；$T$ 越小則越集中（較保守）。
