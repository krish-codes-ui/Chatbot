from google import genai
from google.genai import types


class ChatBot:
    def __init__(self,api_key):

        self.client=genai.Client(api_key=api_key)
        self.chat = self.client.chats.create(model="gemini-2.5-flash")
        try:
            with open('file.txt', 'r') as a:
                self.conversation_log = a.read()
        except FileNotFoundError:
            self.conversation_log=""
        


    def log_message(self,user_message,Bot_message):
        self.conversation_log += f"User: {user_message}"
        self.conversation_log += f"Bot: {Bot_message}"
        self.b = open('file.txt', 'a')
        self.b.write(f"User: {user_message}\n")
        self.b.write(f"Bot: {Bot_message}\n\n")
        self.b.close()

    def get_response(self, user_message):

        response = self.chat.send_message(
            message = [self.conversation_log, user_message],
            config = types.GenerateContentConfig(
        #   thinking_config=types.ThinkingConfig(thinking_budget = 0)) # 0-1 
        system_instruction = " Im providing you 2 inputs, one with old chats and the next one is the new user input. Provide the right answer to the client with the previous chats available and also dont make mistakes.Decide if you want to create a new explanation or want to continue with older ways.",
        temperature =0.1    #0-2 | amount of creativity
        )
        )
        self.log_message(user_message, response.text)
        return response.text


        
            