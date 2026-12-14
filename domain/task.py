class Task:
    """Entidad del dominio: representa una tarea y sus reglas."""
    def __init__(self, task_id, title, completed=False):
        title = title.strip()
        if not title:
            raise ValueError("El título de la tarea es obligatorio.")
        if len(title) > 120:
            raise ValueError("El título no puede superar 120 caracteres.")
        self.id = task_id
        self.title = title
        self.completed = completed

    def toggle(self):
        self.completed = not self.completed

    def rename(self, title):
        title = title.strip()
        if not title:
            raise ValueError("El título de la tarea es obligatorio.")
        if len(title) > 120:
            raise ValueError("El título no puede superar 120 caracteres.")
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title, "completed": self.completed}
