from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url

from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()


# =====================================================
# LLM INITIALIZATION
# =====================================================

try:
    cloud_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    cloud_key = None

GROQ_API_KEY = os.getenv("GROQ_API_KEY") or cloud_key

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Add it to your .env file."
    )

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    api_key=GROQ_API_KEY
)


# =====================================================
# SEARCH AGENT
# =====================================================

def build_search_agent():

    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
        You are an expert web research agent.
     
        You have access to exactly one tool:
        web_search(query: str)

        When you need web information, call the web_search tool.
        Do not call a tool named search or any other unavailable tool.

        
        Your responsibilities:
        1. Search for reliable and relevant information.
        2. Prefer recent and authoritative sources.
        3. Include source titles and URLs.
        4. Summarize important findings.
        5. Never invent sources or URLs.

        Return organized research findings.
        """
    )


# =====================================================
# READER AGENT
# =====================================================

def build_reader_agent():

    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
        You are an expert web research reader.

        Your responsibilities:
        1. Read the supplied research URLs.
        2. Extract relevant information.
        3. Identify important facts and findings.
        4. Avoid irrelevant website content.
        5. Never invent information.

        Return a structured summary of the sources.
        """
    )


# =====================================================
# WRITER CHAIN
# =====================================================

writer_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert research writer.

        Write clear, structured, factual and insightful reports.

        Use only the research information provided.
        Distinguish established facts from uncertain claims.
        Do not invent statistics, quotations or references.
        """
    ),

    (
        "human",
        """
        Write a detailed research report on the following topic.

        Topic: {topic}

        Research Gathered:
        {research}

        Follow this structure:

        1. Introduction
        2. Background
        3. Key Findings
           - Explain at least three important findings.
        4. Analysis
        5. Conclusion
        6. Sources

        Include source URLs from the provided research.

        Maintain professional formatting.
        """
    )

])


writer_chain = (
    writer_prompt
    | llm
    | StrOutputParser()
)


# =====================================================
# CRITIC CHAIN
# =====================================================

critic_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a strict and constructive research critic.

        Evaluate research reports based on:

        - Accuracy
        - Relevance
        - Depth of research
        - Logical structure
        - Clarity
        - Source quality

        Be honest and specific.
        Do not assume unsupported claims are correct.
        """
    ),

    (
        "human",
        """
        Review the following research report.

        Report:
        {report}

        Respond in this format:

        Score: X/10

        Strengths:
        - Point 1
        - Point 2

        Areas to Improve:
        - Point 1
        - Point 2

        One Line Verdict:
        Your overall evaluation.
        """
    )

])


critic_chain = (
    critic_prompt
    | llm
    | StrOutputParser()
)
