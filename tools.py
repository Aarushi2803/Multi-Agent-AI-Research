from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
import streamlit as st 
load_dotenv()

# we will Initialize Tavily
TAVILY_API_KEY = (
    os.getenv("TAVILY_API_KEY")
    or st.secrets.get("TAVILY_API_KEY")
)

if not TAVILY_API_KEY:
    raise ValueError(
        "TAVILY_API_KEY is missing. "
        "Add it to Streamlit Cloud Secrets or your local .env file."
    )

# Create actual Tavily client
tavily_client = TavilyClient(
    api_key=TAVILY_API_KEY
)

@tool
def web_search(query: str) -> str:
       """Search the web for recent and reliable information on a topic . Returns Titles , URLs and snippets."""

       results = tavily_client.search(
           query = query,
           max_results=5
        )

       output = []

       for r in results['results']:
          output.append(
               f"Title: {r['title']}\n"
               f"URL: {r['url']}\n"
               f"Snippet: {r['content'][:300]}\n"
          )

       return "\n---\n".join(output)  


@tool 
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(
                url,
                timeout=8,
                headers = {"User-Agent":2 "Mozilla/5.0"}
        ) 
        resp.raise_for_status()

        soup = BeautifulSoup(
                 resp.text,
                 "html.parser"
                )

         # Removing unwanted tags
        for tag in soup(["script","style","nav","footer"]):
            tag.decompose()
        return soup.get_text(separator=" ",strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"