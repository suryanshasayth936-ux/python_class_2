from dotenv import load_dotenv
from langchain_google_genai import GoogleGenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text

load_dotenv()

def build_vector_store(chunks):
    embeddings = GoogleGenAIEmbeddings(model = "")
    vector_store = InMemoryVectorStore.from_texts(texts = [chunk.page_content for chunk in chunks], embedding=embeddings)
    return vector_store

if __name__ == "__main__":
    