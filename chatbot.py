def get_response(user_input):
    """Return a response based on user input"""
    user_input = user_input.lower().strip()
    
    if user_input in ["hello", "hi", "hey"]:
        return "Hi! How can I help you today?"
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks! How about you?"
    elif user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day!"
    elif user_input in ["what is your name", "your name"]:
        return "I'm a simple chatbot. You can call me Bot!"
    elif user_input in ["help", "what can you do"]:
        return "I can respond to greetings, answer how I am, and say goodbye. Try saying 'hello' or 'how are you'!"
    elif user_input in ["thanks", "thank you"]:
        return "You're welcome!"
    else:
        return "I'm not sure how to respond to that. Try 'help' to see what I can do."

print("=== Simple Chatbot ===")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ")
    
    if not user_input.strip():
        continue
    
    response = get_response(user_input)
    print(f"Bot: {response}\n")
    
    if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
        break
