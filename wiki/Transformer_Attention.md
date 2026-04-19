# 注意力機制與 Transformer 內部運作 (Attention & Transformer)

**資料來源**: [[第 3 講：解剖大型語言模型.txt]], [[Attention Is All You Need.txt]]

## Self-Attention 機制
核心目的是讓模型知道「在判斷當前 Token 時，應該要關注上下文中的哪些其他 Token」。
1. **Q, K, V 計算**：將 Embedding 乘上不同矩陣，得出 Query(Q)、Key(K)、Value(V)。
2. **Attention Weight (影響力分數)**：透過計算 Q 與其他詞的 K 的內積 (Dot Product)，得到影響力分數。左方的修飾語、主詞等會有較高的 Attention Weight（如: color 會關注 green，若無特定關聯通常落在句首標籤）。
3. **加權與揉合**：利用算出的分數，將其他詞的 V 進行加權總和，形成揉合了上下文的全新向量。
4. **Causal Attention**：為了實作簡單且保持文字接龍的因果性，主流 LLM 只採用 Causal Attention，即每個詞只能看自己左邊過去的詞，不能看未來的詞。

## Feed Forward Network (FFN)
過完 Attention 機制後，向量會進入全連接層 FFN，乘上權重並加上 Bias，透過 Activation Function (如 ReLU 或 GELU) 進行非線性轉換，這部分也是傳統概念中神經元的運算過程，為模型提供非線性表達能力。
