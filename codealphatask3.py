def chatbot_response(user_input):
    # Convert input to lowercase for case-insensitive matching
    user_input = user_input.lower().strip()
    
    # Predefined responses based on user input
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Try 'hello', 'how are you', or 'bye'."

def run_chatbot():
    print("Welcome to the Chatbot! Type 'bye' to exit.")
    while True:
        # Get user input
        user_input = input("You: ")
        
        # Get chatbot response
        response = chatbot_response(user_input)
        
        # Print response
        print("Bot:", response)
        
        # Exit condition
        if user_input.lower().strip() == "bye":
            break

# Start the chatbot
if __name__ == "_main_":
    run_chatbot()