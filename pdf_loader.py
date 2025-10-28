from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Credit-Card-Fraud-Detection-Analysis.pdf')

doc = loader.load()

print(len(doc))
print(doc[0].page_content)
print(doc[1].metadata)
