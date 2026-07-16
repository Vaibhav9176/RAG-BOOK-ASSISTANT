from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_openai import data
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
load_dotenv()
loader=PyPDFLoader(r"C:\Users\Vaibhav\Desktop\Gen Ai\Rag\doc loader\DeepLearning.pdf")
docs=loader.load()
splitter=RecursiveCharacterTextSplitter(chunk_size=2000,chunk_overlap=200)
chunks=splitter.split_documents(docs)
for i, c in enumerate(chunks):
    try:
        c.page_content.encode("utf-8")
    except UnicodeEncodeError as e:
        print(f"Chunk {i} has bad encoding:", e, repr(c.page_content[:100]))

print("Sample chunk 0:", repr(chunks[0].page_content[:200]) if chunks else "NO CHUNKS")

embedding_model = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-MiniLM-L6-v2")
import re

def clean_text(text):
    # Remove lone surrogates and other invalid unicode
    text = text.encode("utf-8", "ignore").decode("utf-8")
    text = re.sub(r'[\ud800-\udfff]', '', text)
    return text

for c in chunks:
    c.page_content = clean_text(c.page_content)
vectorstore=Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory="./chroma_db"
)