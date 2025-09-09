def chatbot():
    print("Hello! I'm a simple chatbot. How can I help you today?")

    while True:
        user_input = input("You: ").lower()
        
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How are you doing today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, so I don't have feelings, but thank you for asking!")
        elif "what's your name" in user_input or "who are you" in user_input:
            print("Chatbot: I'm a simple chatbot created to assist you.")
        elif "Who is the founder of Python" in user_input or "who invent python"in user_input:
            print("Python was created by Guido van Rossum.")
        elif"what is python"in user_input:
            print("Python is a high-level programming language.")
        elif "add" or "substract" or "multiply" or "divide" in user_input:
            a = int(input("Enter first no."))
            b = int(input("Enter Second no."))
            print(calculator(user_input,a,b))
        elif "bye" in user_input or "exit" in user_input:
            print("Chatbot: Goodbye! Have a great day!")
        
            break
        else:
            print("Chatbot: I'm sorry, I don't understand that. Can you please rephrase?")


def calculator(operation,a,b):
            if operation=="add":
                return a + b
            elif operation=="substract":
                return a - b
            elif operation=="multiply":
                return a * b
            elif operation=="divide":
                return a / b
     
# run the chatbot
chatbot()
   
