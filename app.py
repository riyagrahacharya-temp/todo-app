import json
import os
import uuid
from flask import Flask, redirect, render_template, request

app = Flask(__name__)
DATA_FILE = os.environ.get("DATA_FILE", "data/todos.json")
APP_TITLE = os.environ.get("APP_TITLE", "Today")


def load():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save(todos):
    os.makedirs(os.path.dirname(DATA_FILE) or ".", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(todos, f)


@app.get("/")
def home():
    return render_template("index.html", todos=load(), title=APP_TITLE)


@app.post("/add")
def add():
    text = request.form.get("text", "").strip()
    if text:
        save(load() + [{"id": uuid.uuid4().hex, "text": text, "done": False}])
    return redirect("/")


@app.post("/toggle/<todo_id>")
def toggle(todo_id):
    todos = load()
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = not t["done"]
    save(todos)
    return redirect("/")


@app.post("/delete/<todo_id>")
def delete(todo_id):
    save([t for t in load() if t["id"] != todo_id])
    return redirect("/")
