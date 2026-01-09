from gemini import ChatBot
from chatbot import GUI
from tkinter import Tk



api_key =  "AIzaSyBn93dLed3ngS52XZyXJBHQDWm3svXQlSE"
chatBot = ChatBot(api_key)
root = Tk()

SPARKY = GUI(root, chatBot)
root.mainloop()

# while True:
#     user_input = input("User: ")
#     res = chatBot.get_response(user_input)
#     print(f"Bot: {res}")


