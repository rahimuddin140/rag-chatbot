from pathlib import Path

from load import load_pdf
from split import split_text
from embed import build_vector_store


def ask(store, question, k=3):
    results = store.similarity_search(question, k=k)
    context = ""
    for result in results:
        context += result.page_content
    return context


if __name__ == "__main__":
    pdf_path = Path(__file__).with_name("sample_company_handbook.pdf")
    store = build_vector_store(split_text(load_pdf(str(pdf_path))))
    question = input("question: ")
    print(ask(store, question))
