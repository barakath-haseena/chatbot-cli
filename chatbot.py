def chatbot():
    print("Hello! I’m ChatBot . Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == "bye":
            print("ChatBot: Goodbye! Have a great day! 👋")
            break
        
        elif "hello" in user_input or "hi" in user_input:
            print("ChatBot: Hello there! How can I help you today?")
        
        elif "how are you" in user_input:
            print("ChatBot: I’m just code, but I’m feeling great! 😄")
        
        elif "your name" in user_input:
            print("ChatBot: I’m your friendly Python chatbot.")
        
        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"ChatBot: The current time is {current_time}")
        
        elif "joke" in user_input:
            print("ChatBot: Why don’t skeletons fight each other? Because they don’t have the guts! 😂")
        
        else:
            print("ChatBot: I’m not sure how to respond to that yet.")

if __name__ == "__main__":
    chatbot()