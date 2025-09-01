# from langchain_community.chat_models import ChatOllama
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser
# from pydantic import BaseModel, Field

# # Define Pydantic schema
# class UserQuery(BaseModel):
#     query: str = Field(description="Answer of the capital city")

# parser = PydanticOutputParser(pydantic_object=UserQuery)

# prompt = PromptTemplate(
#     template=(
#         "Gives the capital city of {query}.\n {format_instructions}"
#     ),
#     input_variables=["query"],
#     partial_variables={"format_instructions": parser.get_format_instructions()}
# )


# llm = ChatOllama(model="mistral:latest")

# chain = prompt | llm | parser

# query = input("Enter your query: ")
# res = chain.invoke({"query": query})

# print(res.query)




# from langchain_ollama import OllamaLLM 
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from langchain.schema.runnable import RunnablePassthrough,RunnableSequence, RunnableLambda , RunnableParallel

# def wordcounter(text):
#     return len(text.split())

# runnable_wordcounter = RunnableLambda(wordcounter)

# model = OllamaLLM(model="mistral")

# prompt = PromptTemplate(
#     template = "Generate a funny joke for {topic}" , 
#     input_variables = ["topic"]
# )

# parser = StrOutputParser()

# joke_gen_chain = prompt | model | parser

# parallel_chain = RunnableParallel({
#     'joke' : RunnablePassthrough(),
#     'word_count' : runnable_wordcounter
# })

# final_chain = joke_gen_chain | parallel_chain

# res = final_chain.invoke({"topic" : "AI"})

# print(res['joke'])
# print(res['word_count'])

# print(final_chain.get_graph().print_ascii())



# from langchain_ollama import OllamaLLM 
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import PydanticOutputParser ,StrOutputParser
# from langchain_core.runnables import RunnablePassthrough , RunnableBranch , RunnableLambda
# from pydantic import BaseModel, Field

# parser2 = StrOutputParser()

# from typing import Literal

# class EmailType(BaseModel):
#       email :  Literal["complain" , "refund" , "general"]=Field(description="Which type of email is this  , is this for complain or refund or an general email")

# parser = PydanticOutputParser(pydantic_object=EmailType)

# prompt = PromptTemplate(
#     template=(
#         "Classify the email into one of the following categories: complain, refund, general.\n"
#         "Return a JSON object with exactly one field 'email' whose value is a string, "
#         "not a list.\n"
#         "Email content: {email_content}\n\n"
#         "{format_instructions}"
#     ),
#     input_variables=["email_content"],
#     partial_variables={"format_instructions": parser.get_format_instructions()}
# )


# model = OllamaLLM(model="mistral")

# category_chain = prompt|model|parser





# prompt2 = PromptTemplate(
#       template="Generate a proper response for a complain email: {email_content}",
#       input_variables=["email_content"]
# )

# prompt3 = PromptTemplate(
#       template="Generate a proper response for a refund email: {email_content}",
#       input_variables=["email_content"]
# )

# prompt4 = PromptTemplate(
#       template="Generate a proper response for a general email: {email_content}",
#       input_variables=["email_content"]
# )

# branched_chain = RunnableBranch(
#       (lambda x:x.email=="complain", prompt2|model|parser2),
#       (lambda x:x.email=="refund", prompt3|model|parser2),
#       (lambda x:x.email=="general", prompt4|model|parser2) ,


#     RunnableLambda(lambda x: "could not classify email")
# )

# final_chain = category_chain | branched_chain

# final_chain.get_graph().print_ascii()

# res = final_chain.invoke({"email_content": "I want to know about the status of my order when will be it delivered?"})

# print("running....")

# print(res)

# chatbot with brain or history 

# from langchain_ollama import OllamaLLM
# from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
# from langchain_core.output_parsers import StrOutputParser
# import streamlit as st

# #labels for chat history maintain 
# from langchain_core.messages import AIMessage, HumanMessage, SystemMessage  # no need now because chat prompt se system user ke baare m pta hi chal jata nad message place holder help sending prev message combine new user query to it 

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# prompt = ChatPromptTemplate([
#     ('system' , 'You are a helpful assistant. pls help in answering user queries'),
#     MessagesPlaceholder(variable_name = "chat_history"),
#     ('human' , '{query}')
# ])

# model = OllamaLLM(model="mistral") 

# parser = StrOutputParser()

# st.title("Nitin's Chatbot")
# query = st.text_input("Enter Human query: ")
# if query:
#       chain = prompt | model|parser
#       res = chain.invoke({'chat_history' : st.session_state.chat_history , 'query':query})
#       st.write('AI:', res)
#       st.session_state.chat_history.append(HumanMessage(content=query))
#       st.session_state.chat_history.append(AIMessage(content=res))
#       print(st.session_state.chat_history)











