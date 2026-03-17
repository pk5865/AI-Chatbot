from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

chatbot = ChatBot("FreeBirdsBot")

trainer = ListTrainer(chatbot)

trainer.train([
    "Hi","Hello",
    "How are you?","I am fine",
    "What are you doing?","Just chatting",
    "Bye","Goodbye"
])

def get_bot_response(message):
    response = chatbot.get_response(message)
    return str(response)