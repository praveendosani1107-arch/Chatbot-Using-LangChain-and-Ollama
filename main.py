from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Respond clearly and simply."),
        ("human", "{question}")
    ]
)
st.title("🔗 LangChain Demo")
input_text = st.text_input("🔍 Enter a topic to search")


llm = Ollama(model="gemma3:4b")
output_parser = StrOutputParser()

chain = prompt | llm | output_parser