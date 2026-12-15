
"""
Buildathon 2 Project - Task Manager

Run:
    python app.py

Open:
    http://127.0.0.1:8000
"""

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# ---------- Data ----------
tasks = []


# ---------- Home Page ----------
@app.route("/")
def home():
    return render_template("index.html", items=tasks)


# ---------- Add Task ----------
@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("item", "").strip()

    if task:
        tasks.append({
            "name": task,
            "completed": False
        })

    return redirect(url_for("home"))


# ---------- Complete Task ----------
@app.route("/complete/<int:task_id>")
def complete(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = not tasks[task_id]["completed"]

    return redirect(url_for("home"))


# ---------- Delete Task ----------
@app.route("/delete/<int:task_id>")
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)

    return redirect(url_for("home"))


# ---------- About Page ----------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------- Statistics Page ----------
@app.route("/stats")
def stats():
    total = len(tasks)
    completed = sum(1 for task in tasks if task["completed"])
    pending = total - completed

    return render_template(
        "stats.html",
        total=total,
        completed=completed,
        pending=pending
    )


if __name__ == "__main__":
    app.run(debug=True, port=8000)
