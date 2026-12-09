from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()

def build_vector_store(chunks):
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    vector_store = InMemoryVectorStore.from_texts(
    texts=chunks,
    embedding=embeddings,
    )
    return vector_store

if __name__ == "__main__":
    text = load_pdf("/Users/suryanshasayth/Pgms/Python/Lectures/3rd_Dec/sample pdf/Comprehensive Guide to Common Illnesses & Symptom Reference.pdf")
    chunks = split_text(text)
    vector_store = build_vector_store(chunks)