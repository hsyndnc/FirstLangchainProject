from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash" , temprature=0.1, GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY"))

messages=[
    SystemMessage(content="Translate the following from English to Spanish."),
    HumanMessage(content="Hi")
]

parser=StrOutputParser()

chain=model|parser

response=chain.invoke(messages)

print(response) 