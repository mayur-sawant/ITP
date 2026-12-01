from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

# Set GOOGLE_API_KEY in your environment before running this script.

# 🤖 Initialize the model (gemini-1.5-flash is fast/cost-effective; use "gemini-1.5-pro" for more power)
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    temperature=0.7,
)

# 🧠 Memory so the bot "remembers" what you said earlier in the session
memory = ConversationBufferMemory(return_messages=True)

# 🔗 Chain: ties LLM + memory together
chain = ConversationChain(llm=llm, memory=memory, verbose=False)

# 💬 Terminal chat loop
print("🤖 Gemini Terminal Chatbot (type 'exit', 'quit', or 'q' to stop)\n")

while True:
    try:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "q"]:
            print("\nGoodbye! 👋\n")
            break

        # chain.invoke expects {"input": "..."} and returns {"response": "..."}
        response = chain.invoke({"input": user_input})
        print(f"\nGemini: {response['response']}\n")
    except KeyboardInterrupt:
        print("\n\nGoodbye! 👋\n")
        break
