from abc import ABC, abstractmethod

class TaskUseCasesPort(ABC):
    """Puerto de entrada: operaciones que ofrece la aplicación."""
    @abstractmethod
    def create_task(self, title): pass

    @abstractmethod
    def list_tasks(self): pass

    @abstractmethod
    def toggle_task(self, task_id): pass

    @abstractmethod
    def rename_task(self, task_id, title): pass

    @abstractmethod
    def delete_task(self, task_id): pass
