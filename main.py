from assistant import chain


print("🤖 Hello! I'm a real-time AI assistant. What's new?")

while True:
    try:
        user_query = input("You: ")
        if user_query.lower() in ["exit", "quit"]:
            print("🤖 Goodbye!")
            break
        
        print("🤖 Thinking...")
        
        # This one line runs the whole RAG process
        response = chain.invoke({"question": user_query})
        print(f"🤖: {response}")

    except Exception as e:
        print(f"An error occurred: {e}")