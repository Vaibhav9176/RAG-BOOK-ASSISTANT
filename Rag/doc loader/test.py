from langchain_community.document_loaders import TextLoader

loader = TextLoader(
    r"C:\Users\Vaibhav\Desktop\Gen Ai\Rag\doc loader\test.txt"
)

data = loader.load()
print(data)