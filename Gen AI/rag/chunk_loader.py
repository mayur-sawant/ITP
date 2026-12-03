from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os
import tempfile
load_dotenv()


def analize_file(uploaded_file) -> str:
    """Load a file and return an AI-generated analysis."""
    if uploaded_file is None:
        raise ValueError("Please upload a PDF file.")

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not configured.")

    temp_path = None
    try:
        if hasattr(uploaded_file, "getvalue"):
            suffix = os.path.splitext(uploaded_file.name)[1].lower()
            if suffix != ".pdf":
                raise ValueError("Please upload a PDF file.")

            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name
        else:
            temp_path = str(uploaded_file)
            if not temp_path.lower().endswith(".pdf"):
                raise ValueError("Please upload a PDF file.")

        documents = PyPDFLoader(temp_path).load()
    finally:
        if temp_path and hasattr(uploaded_file, "getvalue") and os.path.exists(temp_path):
            os.remove(temp_path)

    if not documents:
        raise ValueError("The PDF did not contain any readable text.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.7,
        api_key=api_key
    )


    prompt = PromptTemplate(template = "analyse the product:\n{document}", input_variables=["document"])

    parser = StrOutputParser()

    chain = prompt | llm | parser

    summary = chain.invoke({"document": documents[0].page_content})


    print("Number of documents loaded:", len(documents))
    print("Summary:", summary)
    return summary