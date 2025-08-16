# Simple Rule-Based Chatbot in Python

print("🤖 Chatbot: Hello! I am your chatbot. Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user in ["hi", "hello", "hey"]:
        print("🤖 Chatbot: Hello there! How are you?")
    
    elif "how are you" in user:
        print("🤖 Chatbot: I'm just a program, but I'm doing great! What about you?")
    
    elif "your name" in user:
        print("🤖 Chatbot: I'm a simple Python chatbot 😊")
    
    elif "weather" in user:
        print("🤖 Chatbot: I can't check the weather right now, but I hope it's nice where you are!")
    
    elif "bye" in user or "exit" in user:
        print("🤖 Chatbot: Goodbye! Have a great day! 👋")
        break
    
    else:
        print("🤖 Chatbot: Sorry, I don't understand that. Can you rephrase?")
