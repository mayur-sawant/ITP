import os
from urllib.parse import urlsplit

from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


def analyze_url(url: str) -> str:
    """Load a web page and return an AI-generated analysis."""
    url = url.strip()
    parsed_url = urlsplit(url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.hostname:
        raise ValueError("Enter a valid http:// or https:// URL.")
    if parsed_url.username or parsed_url.password:
        raise ValueError("URLs containing embedded credentials are not supported.")

    load_dotenv()
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Set GOOGLE_API_KEY in your environment or .env file.")

    documents = WebBaseLoader([url]).load()
    page_content = "\n\n".join(
        document.page_content.strip()
        for document in documents
        if document.page_content.strip()
    )
    if not page_content:
        raise ValueError("No readable page content was found at that URL.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        api_key=api_key,
    )
    prompt = PromptTemplate(
        template="Analyze the web page and summarize its key information:\n{document}",
        input_variables=["document"],
    )
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"document": page_content})
