# Modela las tareas y su gestión
import json


class Task:
    def __init__(self, id, description, completed=False):
        self.id = id
        self.description = description
        self.completed = completed

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"[{status}] {self.id}: {self.description}"


class TaskManager:

    FILENAME = "tasks.json"

    def __init__(self):
        self._tasks = []
        self._next_id = 1

    def add_task(self, description):
        task = Task(self._next_id, description)
        self._tasks.append(task)
        self._next_id += 1
        print(f"Tarea añadida: {task}")
        self.save_tasks()

    def list_tasks(self):
        self.load_tasks()
        if not self._tasks:
            print("No hay tareas.")
        else:
            for task in self._tasks:
                print(task)

    def complete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                task.completed = True
                print(f"Tarea completada: {task}")
                self.save_tasks()
                return
        print(f"No se encontró la tarea con ID {id}.")

    def delete_task(self, id):
        for task in self._tasks:
            if task.id == id:
                self._tasks.remove(task)
                print(f"Tarea eliminada: {task}")
                self.save_tasks()
                return
        print(f"No se encontró la tarea con ID {id}.")

    def load_tasks(self):
        try:
            with open(self.FILENAME, 'r') as file:
                data = json.load(file)
                self._tasks = [Task(item["id"], item["description"], item["completed"]) for item in data]
                self._next_id = max(task.id for task in self._tasks) + 1
        except FileNotFoundError:
            print(f"No se encontró el archivo {self.FILENAME}. Se iniciará con una lista vacía.")
        except json.JSONDecodeError:
            print(f"Error al decodificar el archivo {self.FILENAME}. Se iniciará con una lista vacía.")

    def save_tasks(self):
        with open(self.FILENAME, 'w') as file:
            json.dump([{"id": task.id, "description": task.description, "completed": task.completed} for task in self._tasks], file, indent=4)
