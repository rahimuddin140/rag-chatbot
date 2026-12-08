from pathlib import Path

from dotenv import load_dotenv
from langchain_ollama import ChatOllama

from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import ask as retrieve

load_dotenv()
llm = ChatOllama(model="qwen2.5:1.5b")


def ask(question, context):
    prompt = f"Answer from the context.\nContext: {context}\nQuestion: {question}"
    answer = llm.invoke(prompt)
    return answer.content


if __name__ == "__main__":
    pdf_path = Path(__file__).with_name("sample_company_handbook.pdf")
    text = load_pdf(str(pdf_path))
    texts = split_text(text)
    store = build_vector_store(texts)
    print("Chat with your PDF: type 'exit' to quit.")
    while True:
        question = input("question: ")
        if question.lower() == "exit":
            break
        print(ask(question, retrieve(store, question)))
