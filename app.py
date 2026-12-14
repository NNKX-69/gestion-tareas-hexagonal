from flask import Flask, render_template, request, redirect, url_for, flash
from domain.task import Task
from adapters.repository import InMemoryTaskRepository
from application.task_service import TaskService

app = Flask(__name__)
app.secret_key = "clave-local-de-desarrollo"
repository = InMemoryTaskRepository()
service = TaskService(repository)

@app.get("/")
def index():
    return render_template("index.html", tasks=service.list_tasks())

@app.post("/tasks")
def create_task():
    title = request.form.get("title", "").strip()
    try:
        service.create_task(title)
        flash("Tarea registrada correctamente.", "success")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("index"))

@app.post("/tasks/<int:task_id>/toggle")
def toggle_task(task_id):
    try:
        service.toggle_task(task_id)
    except (ValueError, KeyError) as error:
        flash(str(error), "error")
    return redirect(url_for("index"))

@app.post("/tasks/<int:task_id>/edit")
def edit_task(task_id):
    title = request.form.get("title", "").strip()
    try:
        service.rename_task(task_id, title)
        flash("Tarea actualizada.", "success")
    except (ValueError, KeyError) as error:
        flash(str(error), "error")
    return redirect(url_for("index"))

@app.post("/tasks/<int:task_id>/delete")
def delete_task(task_id):
    try:
        service.delete_task(task_id)
        flash("Tarea eliminada.", "success")
    except KeyError as error:
        flash(str(error), "error")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, port=5001)
