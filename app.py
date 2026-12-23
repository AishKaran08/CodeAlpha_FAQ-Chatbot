
from chatbot import get_response

print("================================")
print("     CARTEASE // E-COMMERCE FAQ CHATBOT")
print("================================")
print("Hello! How can I help you today?")
print("Type 'exit' to close the chatbot.")

while True:
    user_question = input("\nYou: ")

    if user_question.lower() == "exit":
        print("Bot: Thank you for chatting with us!")
        break

    answer = get_response(user_question)

    print("Bot:", answer)
