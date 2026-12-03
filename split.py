from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf

def split_text(text):
  splitter = RecursiveCharacterTextSplitter(chunk_size = 100, chunk_overlap = 20)
  return splitter.split_text(text)
  return chunks

if __name__ == "__main__":
  chunks = split_text(load_pdf("Sample.pdf/Study.pdf"))
  print(len(chunks))
  print(chunks[0].page_content)
  