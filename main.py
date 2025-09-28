from langchain_community.chat_models import ChatOllama
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

def run_chatbot():
    # Use an Ollama model (make sure you have pulled one, e.g., `ollama pull llama2`)
    llm = ChatOllama(model="llama3")

    # Add memory so the bot remembers conversation context
    memory = ConversationBufferMemory()

    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=True
    )

    print("🤖 Chatbot ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        response = conversation.predict(input=user_input)
        print("Bot:", response)
run_chatbot()        
