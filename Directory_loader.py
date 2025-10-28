from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path ="pdfs_files",
    glob = "*.pdf",
    loader_cls = PyPDFLoader
)

doc = loader.load()
# print(len(doc))

# print(doc[1].page_content)
# print(doc[1].metadata)


doc = loader.load()
# doc = loader.lazy_load()

for document in doc:
    print(document.metadata)