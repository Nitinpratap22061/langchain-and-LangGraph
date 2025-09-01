import requests
import streamlit as st

def response_from_api(input_text):
    response = requests.post(
        "http://localhost:8000/chat/invoke",
        json={"input":{"question": input_text}}
    )

    return response.json()['output']

# Streamlit framework
st.title('Langchain Demo With LLAMA2 API')
input_text = st.text_input("Search the topic you want")
if input_text:
    with st.spinner("Generating result..."):
        try:
            result = response_from_api(input_text)
            st.write(result)
        except Exception as e:
            #full error show
            #full error should show
            print(e)
            st.error("An error occurred while processing your request.")

            