from flask import Flask
import os

app=Flask(__name__)

@app.route("/")
def home():
    return "Flask with Kubernets Security Running"
@app.route("/health")
def health():
    return "OK"

@app.route("/secret")
def secret():
    return f"DB Password Loaded : {os.getenv("DB_PASSWORD")}"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)