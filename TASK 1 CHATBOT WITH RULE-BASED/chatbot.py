import tkinter as tk
from tkinter import scrolledtext
import random
import datetime


# =========================
# CHATBOT RESPONSE FUNCTION
# =========================

def chatbot_response(user_input):

    user_input = user_input.lower()

    greetings = [
        "Hello!",
        "Hi there!",
        "Hey!",
        "Nice to meet you!"
    ]

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why was the computer cold? It forgot to close Windows!",
        "Why did the Python programmer wear glasses? Because he couldn't C!"
    ]

    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return random.choice(greetings)

    elif "how are you" in user_input:
        return "I am doing great. Thanks for asking!"

    elif "your name" in user_input:
        return "My name is RuleBot Advanced."

    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        return f"Current time is {current_time}"

    elif "date" in user_input:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}"

    elif "joke" in user_input:
        return random.choice(jokes)

    elif "help" in user_input:
        return (
            "You can ask:\n"
            "• hello\n"
            "• how are you\n"
            "• what is your name\n"
            "• tell me a joke\n"
            "• time\n"
            "• date\n"
            "• bye"
        )

    elif "bye" in user_input:
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I don't understand that."


# =========================
# SEND MESSAGE FUNCTION
# =========================

def send_message():

    user_message = user_input_box.get()

    if user_message.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_message + "\n")

    response = chatbot_response(user_message)

    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    user_input_box.delete(0, tk.END)

    chat_area.yview(tk.END)


# =========================
# MAIN WINDOW
# =========================

window = tk.Tk()
window.title("Advanced Rule-Based Chatbot")
window.geometry("700x600")
window.configure(bg="#1e1e1e")


# =========================
# TITLE LABEL
# =========================

heading = tk.Label(
    window,
    text="Advanced Rule-Based Chatbot",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)

heading.pack(pady=10)


# =========================
# CHAT AREA
# =========================

chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=70,
    height=25,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white"
)

chat_area.pack(padx=10, pady=10)

chat_area.insert(tk.END, "Bot: Hello! I am your advanced chatbot.\n")
chat_area.insert(tk.END, "Bot: Type 'help' to see commands.\n\n")


# =========================
# INPUT FRAME
# =========================

input_frame = tk.Frame(window, bg="#1e1e1e")
input_frame.pack(pady=10)


# =========================
# USER INPUT BOX
# =========================

user_input_box = tk.Entry(
    input_frame,
    width=45,
    font=("Arial", 14)
)

user_input_box.grid(row=0, column=0, padx=10)


# =========================
# SEND BUTTON
# =========================

send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=10,
    command=send_message
)

send_button.grid(row=0, column=1)


# =========================
# EXIT BUTTON
# =========================

exit_button = tk.Button(
    window,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=10,
    command=window.destroy
)

exit_button.pack(pady=10)


# =========================
# ENTER KEY SUPPORT
# =========================

window.bind('<Return>', lambda event: send_message())


# =========================
# RUN APPLICATION
# =========================

window.mainloop()