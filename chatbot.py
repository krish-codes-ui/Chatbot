from tkinter import scrolledtext
import tkinter as tk

class GUI: 
    def __init__(self,root,bot):
        self.root=root
        # self.bot = bot
        root.geometry("400x600")

        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial",10))
        self.chat_area.pack(padx=10,pady=12, fill=tk.BOTH, expand=True)
        self.chat_area.config(state=tk.DISABLED) # disabling some config commands

        self.user_input=tk.Entry(root, font=('Arial',12))
        self.user_input.pack(padx=10, pady=10, fill = tk.X)
        self.user_input.bind("<return>", self.send_message)


        # user_input="here input comes"

    def update_chat_window(self,message):
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, message)
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.yview(tk.END)
        return

    def send_message(self, event=None):
        user_message = self.user_input.get().strip()
        if not user_message: return
        
        bot_reply = self.bot
        self.update_chat_window(f"you:{user_message}")   
        self.update_chat_window(f"Bot: {bot_reply}")    
