import os
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

from langchain_experimental.agents.agent_toolkits.pandas.base import (
    create_pandas_dataframe_agent,
)
from langchain_google_genai import ChatGoogleGenerativeAI

from src.logger.base import BaseLogger
from src.models.llms import load_llm

# ==== Load ENV & khởi tạo logger/LLM ====
load_dotenv()
logger = BaseLogger()


MODEL_NAME = ChatGoogleGenerativeAI(
    model="gemini-pro",
    google_api_key="YAIzaSyDijuRuAAZErC2V8Zuv66pYC6xB6lENiV8"
)

def process_query(da_agent,query):
    pass

def main():

    # set up streamlit interface
    st.set_page_config(
        page_title="Smart Data Analysis Tool",
        page_icon="",
        layout="centered"
    )
    st.header("# Smart Data Analysis Tool #")
    st.write("### Welcome to our data analysis tool . This tools can assist your daily data analysis tasks . Please enjoy!")
    #   load llm model

    llm = load_llm(model_name=MODEL_NAME)
    logger.info(f"### Successfully loader {MODEL_NAME} !###")

    # Upload csv file
    with st.sidebar:
        upload_file = st.file_uploader("Upload your csv file here" ,type= "csv")

    # Initial chat history
    if "history" not in st.session_state:
        st.session_state.history = []

    # Read  csv file
    if upload_file is not None:
        st.session_state.df = pd.read_csv(upload_file)
        st.write("### Your upload data: " ,st.session_state.df.head())

    # create data analysis agent to query with our data
    da_agent  = create_pandas_dataframe_agent(
        llm = llm,
        df = st.session_state.df,
        agent_type = "tool-calling",
        allow_dangerous_code  = True,
        verbose = True,
        return_intermediate_steps = True,
    )
    logger.info("### Successfully loaded data analysis agent ! ###")
    # Input query  and process query
    query  = st.text_input("Enter your questions: ")
    if st.button("Run query"):
        with st.spinner("Processing . . ."):
            process_query(da_agent,query)

    # Display chat history

    pass

if __name__ == '__main__':
    main()