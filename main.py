from fastapi import FastAPI,Form
import mysql.connector
import ollama
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

#Conexion a base de datos, por lo pronto desactivada:
conn=mysql.connector.connector(
    host="localhost",
    user="root",
    passwd="1234",
    database="chats"
)

@app.post("/generate")
def generate(prompt: str):
    response = ollama.chat(model="mistral", messages=[{"role": "user", "content": prompt}])
    return {"response": response["message"]["content"]}

@app.get("/")
def welcome():
    return "Welcome to Chatbot API"