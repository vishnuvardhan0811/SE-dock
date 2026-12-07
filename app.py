# Exp 21 - Flask To-Do Application
from flask import Flask, request
app = Flask(__name__)
tasks = []

@app.route("/")
def home():
    return {"tasks": tasks}

@app.route("/add")
def add():
    tasks.append(request.args.get("task"))
    return {"tasks": tasks}

app.run(host="0.0.0.0", port=5000)