from domain.task import Task
from application.ports.task_use_cases import TaskUseCasesPort

class TaskService(TaskUseCasesPort):
    """Servicio de aplicación: implementa los casos de uso."""
    def __init__(self, repository):
        self.repository = repository

    def create_task(self, title):
        task = Task(self.repository.next_id(), title)
        self.repository.add(task)
        return task

    def list_tasks(self):
        return self.repository.list_all()

    def toggle_task(self, task_id):
        task = self.repository.get(task_id)
        if task is None:
            raise KeyError("No se encontró la tarea.")
        task.toggle()
        return task

    def rename_task(self, task_id, title):
        task = self.repository.get(task_id)
        if task is None:
            raise KeyError("No se encontró la tarea.")
        task.rename(title)
        return task

    def delete_task(self, task_id):
        if not self.repository.delete(task_id):
            raise KeyError("No se encontró la tarea.")
