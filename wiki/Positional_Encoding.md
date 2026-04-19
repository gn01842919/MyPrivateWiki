# Positional Encoding (位置編碼)

**來源連結**: [[Attention Is All You Need]], [[Transformer]]

## 背景
由於 [[Transformer]] 模型沒有使用任何遞迴 (Recurrence) 或卷積 (Convolution)，它本身無法得知序列中字詞的「絕對或相對位置」資訊。為了解決這個問題，必須要在輸入的 Embedding 中注入位置資訊。

## 實作方式
在 Encoder 與 Decoder 的底層輸入端，會加上 Positional Encodings。
- 在《Attention Is All You Need》中，作者使用了不同頻率的 **Sine (正弦) 與 Cosine (餘弦)** 函數來進行位置編碼。
- 好處是模型可以很容易學習到以相對位置來進行關注 (Attend)，因為對於任何固定的位移量 $k$，位置 $P E_{pos+k}$ 都可以表示成 $P E_{pos}$ 的線性函數。
- 這些編碼的維度和一般 Word Embeddings 相同，可以直接相加注入。
