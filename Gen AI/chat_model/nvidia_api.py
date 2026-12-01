import os
import re

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableBranch

load_dotenv()

MODEL_NAME = "nvidia/nemotron-3.5-lightning:free"
BASE_URL = "https://openrouter.ai/api/v1"

INTENT_KEYWORDS = {
    "returns": ("return", "refund", "exchange", "wrong item", "damaged"),
    "cancellations": ("cancel", "cancellation"),
    "payments": ("payment", "paid", "charge", "charged", "billing", "checkout"),
    "orders": ("order", "tracking", "track", "package"),
    "shipping": ("shipping", "delivery", "delivered", "arrive", "late"),
    "products": ("product", "item", "size", "color", "stock", "available"),
}

SUPPORT_INSTRUCTIONS = {
    "cancellations": (
        "Help with order cancellations. You cannot access or change orders. Direct the "
        "customer to the order-management page in their account or the store's support "
        "team, and do not claim that an order was cancelled."
    ),
    "orders": (
        "Help with order status. You do not have access to order systems or live tracking. "
        "Never claim an order's status. Guide the customer to the tracking link in their "
        "confirmation email or account, and suggest contacting the store's support if it "
        "is missing or unclear."
    ),
    "returns": (
        "Help with returns and refunds. The store's return policy and order data were not "
        "provided, so do not invent deadlines, eligibility, or refund status. Explain that "
        "the customer should check the store's published return policy or contact its support."
    ),
    "shipping": (
        "Help with shipping and delivery. You do not have access to live tracking or the "
        "store's shipping policy. Direct the customer to the tracking link in their order "
        "confirmation or account, and do not promise a delivery date."
    ),
    "payments": (
        "Help with checkout and payment questions. Never request a full card number, "
        "security code, password, or one-time code. Direct the customer to the store's "
        "secure checkout or payment provider for account-specific issues."
    ),
    "products": (
        "Help the customer choose or understand products. Product catalog, stock, and "
        "specifications were not provided; do not make up details. Ask for the product "
        "name or link and the customer's requirements."
    ),
    "general": (
        "Help with general e-commerce customer-support questions. Store-specific policies, "
        "order data, and catalog details were not provided; do not invent them. Ask a "
        "focused follow-up question when needed."
    ),
}


def detect_intent(prompt: str) -> str:
    """Select a support route using simple keyword-based conditions."""
    normalized_prompt = prompt.casefold()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(re.search(rf"\b{re.escape(keyword)}\b", normalized_prompt) for keyword in keywords):
            return intent
    return "general"


def create_model(temperature: float = 1.5) -> ChatOpenAI:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is missing from the .env file")

    return ChatOpenAI(
        api_key=api_key,
        model=MODEL_NAME,
        temperature=temperature,
        base_url=BASE_URL,
    )


def create_support_chain(temperature: float = 0.3) -> RunnableBranch:
    model = create_model(temperature)

    def response_chain(intent: str):
        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a friendly, concise e-commerce customer-support assistant. "
                    "Be honest about limitations and never request sensitive credentials. "
                    f"{SUPPORT_INSTRUCTIONS[intent]}",
                ),
                MessagesPlaceholder(variable_name="history"),
                ("human", "{question}"),
            ]
        )
        return prompt | model | StrOutputParser()

    return RunnableBranch(
        *(
            (
                lambda values, intent=intent: detect_intent(values["question"]) == intent,
                response_chain(intent),
            )
            for intent in INTENT_KEYWORDS
        ),
        response_chain("general"),
    )


def generate_response(
    prompt: str,
    temperature: float = 0.3,
    history: list[dict[str, str]] | None = None,
) -> str:
    messages: list[HumanMessage | AIMessage] = []
    for message in history or []:
        if message["role"] == "user":
            messages.append(HumanMessage(content=message["content"]))
        elif message["role"] == "assistant":
            messages.append(AIMessage(content=message["content"]))

    return create_support_chain(temperature).invoke(
        {"question": prompt, "history": messages}
    )
