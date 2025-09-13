# from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage , SystemMessage , AIMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGroq(
    model="llama-3.3-70b-versatile",  # or your actual model name
     groq_api_key="gsk_****************************************************"
)
histry =[
     SystemMessage(content= 'you are a helpful assistant')
]

while True :
     user = input("you: ")
     histry.append(HumanMessage (content= user))
     if user  == 'exit':
        break 
     result = model.invoke(histry)
     histry.append (AIMessage (content= result.content))
     print("Ai : ",result.content)

print(histry)