from django.shortcuts import render
from django.http import JsonResponse
from .chatbot.chatbot import get_bot_response
import json


def home(request):
    return render(request,"chat.html")


def chat(request):

    if request.method == "POST":

        data = json.loads(request.body)

        message = data["message"]

        reply = get_bot_response(message)

        return JsonResponse({"reply": reply})