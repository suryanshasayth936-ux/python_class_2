from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import PDF_PATH, load_pdf

def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text)
    return chunks

if __name__ == "__main__":
    chunks = split_text(load_pdf(PDF_PATH))
    print(len(chunks))
    print(chunks[0])