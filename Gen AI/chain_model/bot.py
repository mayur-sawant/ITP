import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel

load_dotenv(Path(__file__).with_name(".env"))

MODEL_NAME = "nvidia/nemotron-3.5-lightning:free"
BASE_URL = "https://openrouter.ai/api/v1"


def generate_content(topic: str) -> dict[str, str]:
    """Generate a summary, keywords, and interview questions for a topic."""
    if not topic or not topic.strip():
        raise ValueError("Topic cannot be empty")

    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY or OPENAI_API_KEY is missing")

    llm = ChatOpenAI(
        api_key=api_key,
        model=MODEL_NAME,
        base_url=BASE_URL,
        temperature=0.3,
    )

    parser = StrOutputParser()
    parallel_chain = RunnableParallel(
        summary=ChatPromptTemplate.from_template(
            "Generate summary about {topic}"
        )
        | llm
        | parser,
        keywords=ChatPromptTemplate.from_template(
            "Extract keywords from the following text: {topic}"
        )
        | llm
        | parser,
        questions=ChatPromptTemplate.from_template(
            "Generate 5 interview questions about {topic}"
        )
        | llm
        | parser,
    )
    return parallel_chain.invoke({"topic": topic.strip()})