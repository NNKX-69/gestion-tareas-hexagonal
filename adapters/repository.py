from application.ports.task_repository import TaskRepositoryPort

class InMemoryTaskRepository(TaskRepositoryPort):
    """Adaptador de salida: persistencia temporal en memoria."""
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def next_id(self):
        task_id = self._next_id
        self._next_id += 1
        return task_id

    def add(self, task):
        self._tasks[task.id] = task

    def get(self, task_id):
        return self._tasks.get(task_id)

    def list_all(self):
        return list(self._tasks.values())

    def delete(self, task_id):
        return self._tasks.pop(task_id, None) is not None
