import streamlit as st
from langchain_ollama import OllamaLLM
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain_core.output_parsers import StrOutputParser

st.set_page_config(page_title="LangChain ChatBot", layout="centered")
st.title("🤖 LangChain ChatBot with Memory")

# Setup conversation chain only once
if "conversation" not in st.session_state:
    memory = ConversationBufferMemory(return_messages=True)
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant. Please respond to the user queries."),
        MessagesPlaceholder(variable_name="history"),
        ("user", "{input}")
    ])
    llm = OllamaLLM(model="mistral")
    output_parser = StrOutputParser()

    chain = ConversationChain(
        llm=llm,
        prompt=prompt,
        memory=memory,
        output_parser=output_parser,
        verbose=True,
    )

    st.session_state.conversation = chain  # ✅ Store the chain

# Input box
user_input = st.text_input("pls search")

# Response handling
if user_input:
    response = st.session_state.conversation.invoke({"input": user_input})
    response = response["response"]

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    st.session_state.chat_history.append(("user", user_input))
    st.session_state.chat_history.append(("bot", response))

# ✅ Beautiful GPT-style card chat (LATEST ON TOP)
if "chat_history" in st.session_state:
    st.markdown("---")
    st.subheader("🕒 Chat History")

    # Loop from end to start to show latest first
    for i in range(len(st.session_state.chat_history) - 2, -1, -2):
        try:
            user_msg = st.session_state.chat_history[i][1]
            bot_msg = st.session_state.chat_history[i + 1][1]
        except IndexError:
            continue

        with st.container():
            st.markdown(
                f"""
                <div style="
                    background-color: #1e1e1e;
                    border-radius: 12px;
                    padding: 16px 20px;
                    margin: 12px 0;
                    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
                    color: #f1f1f1;
                    font-family: 'Segoe UI', sans-serif;
                ">
                    <div style="font-weight: 600; margin-bottom: 8px;">
                        👤 <strong>You:</strong> {user_msg}
                    </div>
                    <div style="
                        padding: 12px;
                        background-color: #2e2e2e;
                        border-radius: 8px;
                        border-left: 4px solid #6c63ff;
                        color: #e3e3e3;
                    ">
                        🤖 <strong>Bot:</strong> {bot_msg}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
