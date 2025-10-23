import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

load_dotenv(override=True)

groq_api_key = os.getenv("GROQ_API_KEY")

## let's define a prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant, answer questions to user queries"),
    ("user", "question:{input}")
])

## let's define a function to retrieve the answer from llm
def get_response(llm, question)->str:
    llm_model = ChatGroq(model=llm, api_key=groq_api_key)
    output_parser = StrOutputParser()
    chain = prompt | llm_model | output_parser
    response = chain.invoke({"input":question})
    return response

## streamlit configurations
st.title("Question&Answer LLM Chatbot")

llm = st.selectbox("Select you desired llm model for your question", ["llama-3.1-8b-instant", "openai/gpt-oss-20b", "qwen/qwen3-32b"])

st.write("Ask Questions to LLM Model")

user_input = st.text_input("your question here...")

if st.button("Get Response"):
    if user_input:
        result = get_response(llm=llm, question=user_input)
        st.write(result)
    else:
        st.write("Please privide your query.")