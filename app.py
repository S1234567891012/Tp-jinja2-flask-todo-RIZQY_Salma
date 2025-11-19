
from flask import Flask, render_template, request, redirect, url_for, flash


app = Flask(__name__)

app.secret_key = "1234567890azerty" 

tasks = [
    {"id": 1, "title": "Acheter du pain", "done": False},
    {"id": 2, "title": "Réviser Flask", "done": True},
]

_next_id = max(task["id"] for task in tasks) + 1 if tasks else 1

def get_next_id():
    global _next_id
    nid = _next_id
    _next_id += 1
    return nid

@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if not title:
        flash("Le titre est vide — la tâche n'a pas été ajoutée.", "error")
        return redirect(url_for("index"))
    new_task = {"id": get_next_id(), "title": title, "done": False}
    tasks.append(new_task)
    flash("Tâche ajoutée.", "success")
    return redirect(url_for("index"))
@app.route("/done/<int:task_id>")
def done(task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            break
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
