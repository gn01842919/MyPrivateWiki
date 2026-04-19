import pypdf

def extract_pdf(file_path, out_path):
    reader = pypdf.PdfReader(file_path)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    extract_pdf("e:/AmosWiki/raw/Attention Is All You Need.pdf", "e:/AmosWiki/raw/attention_text.md")
