from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
splitter = CharacterTextSplitter(separator="", chunk_size=2000, chunk_overlap=1)
data=PyPDFLoader(
    r"C:\Users\Vaibhav\Desktop\Gen Ai\Rag\doc loader\GRU.pdf")
docs=data.load()
chunks=splitter.split_documents(docs)
for i in chunks:
    print(i.page_content)