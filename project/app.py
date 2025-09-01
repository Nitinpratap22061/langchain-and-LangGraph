import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS
import time

groq_api_key = ""

st.title("🧠 Groq AI - LangChain RAG App")

# Upload PDF
file = st.file_uploader("Upload a PDF file", type="pdf")

if file is not None:
    # Save the uploaded file to disk
    temp_path = os.path.join("temp_uploaded.pdf")
    with open(temp_path, "wb") as f:
        f.write(file.getbuffer())

    # Only embed once
    if "vectors" not in st.session_state:
        loader = PyPDFLoader(temp_path)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        final_documents = splitter.split_documents(docs)

        embeddings = HuggingFaceEmbeddings()
        st.session_state.vectors = FAISS.from_documents(final_documents, embeddings)

    # Setup LLM and chain
    llm = ChatGroq(groq_api_key=groq_api_key, model_name="llama-3.1-8b-instant")

    prompt = ChatPromptTemplate.from_template("""
    Answer the question based on the provided context only.
    Please provide the correct answer based on the user query or input.
    <context>
    {context}
    </context>
    Question: {input}
    """)

    document_chain = create_stuff_documents_chain(llm, prompt)
    retriever = st.session_state.vectors.as_retriever()
    retrieval_chain = create_retrieval_chain(retriever, document_chain)

    # Chat
    user_input = st.text_input("Enter your question:")
    if user_input:
        response = retrieval_chain.invoke({"input": user_input})
        st.subheader("📌 Answer:")
        st.write(response["answer"])
