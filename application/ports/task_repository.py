from abc import ABC, abstractmethod

class TaskRepositoryPort(ABC):
    """Puerto de salida: contrato que debe cumplir cualquier repositorio."""
    @abstractmethod
    def add(self, task): pass

    @abstractmethod
    def get(self, task_id): pass

    @abstractmethod
    def list_all(self): pass

    @abstractmethod
    def delete(self, task_id): pass
