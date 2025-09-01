#from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"]="langchain-demo"

## Prompt Template

prompt=ChatPromptTemplate.from_messages(
    [
        ("system","Y. Please response tou are a helpful assistanto the user queries"),
        ("user","Question:{question}")
    ]
)
## streamlit framework

st.title('Langchain Demo With LLAMA2 API')
input_text=st.text_input("Search the topic u want")

# ollama LLAma2 LLm 
llm=OllamaLLM(model="mistral")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    with st.spinner("Generating result..."):
     st.write(chain.invoke({"question":input_text}))
    input_text=""

else:
    st.write("Please enter a query to get started.")