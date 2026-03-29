# Punto de entrada de la aplicación
from task_manager import TaskManager
from ai_service import create_simple_task

def print_menu():
    print("Bienvenido al gestor de tareas.")
    print("1. Añadir tarea")
    print("2. Añadir tarea compleja (con IA)")
    print("3. Listar tareas")
  
    print("4. Marcar tarea como completada")
    print("5. Eliminar tarea")
    print("6. Salir")


def main():

    manager = TaskManager()

    try:
        while True:
            print_menu()

            choice = int(input("Seleccione una opción: "))

            match choice:
                case 1:
                    description = input("Descripción de la tarea: ")
                    manager.add_task(description)
                case 2:
                    description = input("Descripción de la tarea compleja: ")
                    subtasks = create_simple_task(description)
                    print("Subtareas generadas:")
                    for subtask in subtasks:
                        if not subtask.startswith("Error"):
                            manager.add_task(subtask)
                        else:
                            print(subtask)
                            break
                case 3:
                      manager.list_tasks()
                case 4:
                    id = int(input("ID de la tarea a completar: "))
                    manager.complete_task(id)
                case 5:
                    id = int(input("ID de la tarea a eliminar: "))
                    manager.delete_task(id)
                case 6:
                    print("Saliendo del gestor de tareas.")
                    break
                case _:
                    print("Opción no válida.")
    except ValueError:
        print("Ocurrió un error: Asegúrese de ingresar un número válido")

if __name__ == "__main__":
    main()
