# Punto de entrada de la aplicación
from task_manager import TaskManager


def print_menu():
    print("Bienvenido al gestor de tareas.")
    print("1. Añadir tarea")
    print("2. Listar tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")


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
                    manager.list_tasks()
                case 3:
                    id = int(input("ID de la tarea a completar: "))
                    manager.complete_task(id)
                case 4:
                    id = int(input("ID de la tarea a eliminar: "))
                    manager.delete_task(id)
                case 5:
                    print("Saliendo del gestor de tareas.")
                    break
                case _:
                    print("Opción no válida.")
    except ValueError:
        print("Ocurrió un error: Asegúrese de ingresar un número válido")

if __name__ == "__main__":
    main()
