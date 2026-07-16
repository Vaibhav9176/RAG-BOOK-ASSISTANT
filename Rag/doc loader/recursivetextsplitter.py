from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
data=PyPDFLoader(
    r"C:\Users\Vaibhav\Desktop\Gen Ai\Rag\doc loader\GRU.pdf")
docs=data.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks=splitter.split_documents(docs)
for i in chunks:
    print(i.page_content)