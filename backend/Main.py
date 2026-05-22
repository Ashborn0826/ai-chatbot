from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.genai as genai
import os
from dotenv import load_dotenv


class chatRequest(BaseModel):
    message: str


load_dotenv()
API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY)




app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

def get_bot_reply(user_message):
    message = user_message.lower()
    chat_completion = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=message
    )
    return chat_completion.text

@app.post("/chat")
async def chat(request: chatRequest):
    reply = get_bot_reply(request.message)
    return {"reply": reply}