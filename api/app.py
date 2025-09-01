#from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
from langserve import add_routes 
from fastapi import FastAPI
import uvicorn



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
        ("system","You are a helpful assistant. Please response to the user queries"),
        ("user","Question:{question}")
    ]
)


# ollama LLAma2 LLm 
llm=OllamaLLM(model="mistral")
output_parser=StrOutputParser()

app = FastAPI(
    title="Langchain Demo With LLAMA2 API",
    description="A simple FastAPI application using Langchain with Ollama LLM.",
    version="1.0.0",
)

add_routes(
    app,
    prompt| llm | output_parser,
    path="/chat",
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)


