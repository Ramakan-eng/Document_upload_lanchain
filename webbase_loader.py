from langchain_community.document_loaders import WebBaseLoader
from bs4 import BeautifulSoup

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

prompt = PromptTemplate(
    template = "give the answer of the -\n {question} -\n{topic}",
    input_variables = ['question','topic']
)

parser = StrOutputParser()




url = "https://www.amazon.in/s?k=iphone+17&adgrpid=70605829428&ext_vrnc=hi&hvadid=590652575263&hvdev=c&hvlocphy=9143874&hvnetw=g&hvqmt=b&hvrand=3668828854873870586&hvtargid=kwd-492303264872&hydadcr=26420_2636094&mcid=670d16afdc0534058679afd5d4d9e471&tag=googinhydr1-21&ref=pd_sl_6u7afn3yij_b"
loader = WebBaseLoader(url)

doc = loader.load()

# print(len(doc))
# print(doc[0].page_content)
chain = prompt|model| parser
ques = input("tell me the question")
print(chain.invoke({'question':ques,"topic":doc[0].page_content}))