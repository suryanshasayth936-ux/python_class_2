import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAI
from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import retrieve

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-2.5-flash")

def ask(question,context):
    prompt = ("answer from the context.context: {context}.question :{question}")
    answer = llm.invoke(prompt)
    return answer.context

if __name__ == "__main__":
    text = load_pdf("/Users/suryanshasayth/Pgms/Python/Lectures/3rd_Dec/sample pdf/Comprehensive Guide to Common Illnesses & Symptom Reference.pdf")
    texts = split_text(text)
    store = build_vector_store(texts)
    print("Chat with your pdf: type 'exit' to quit")

while True:
    question = input("Enter your question: ")
    if question.lower() == "exit":
        break
    print(ask(question, retrieve(store, question)))