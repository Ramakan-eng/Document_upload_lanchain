from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate(
    template = "write a summary for given-\n{topic}",
    input_variables = ['topic']
)

parser = StrOutputParser()

loader = TextLoader("AI.txt")
doc = loader.load()
print(doc)

print(type(doc))
print(len(doc))

print("page_content :",doc[0].page_content)
print("doc_metadata :",doc[0].metadata)

chain = prompt | model | parser

print(chain.invoke({'topic':doc[0].page_content}))