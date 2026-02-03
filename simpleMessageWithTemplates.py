from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()


model=ChatGoogleGenerativeAI(model="gemini-2.5-flash" , temprature=0.1, GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY"))

system_prompt="Translate the following from English to {language}"
prompt_template=ChatPromptTemplate.from_messages([
    ("system",system_prompt),
    ("human","{text}")
])


parser=StrOutputParser()

chain=prompt_template|model|parser

response=chain.invoke({"language":"Spanish","text":"Hi"})

print(response) 