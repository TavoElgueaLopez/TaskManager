# Gestor de Tareas con IA

Un gestor de tareas simple y eficiente desarrollado en Python que utiliza la API de OpenAI para desglosar tareas complejas en subtareas accionables. Incluye funcionalidades básicas de gestión de tareas y soporte para pruebas unitarias.

## Características

- **Gestión básica de tareas**: Agregar, listar, completar y eliminar tareas.
- **Integración con IA**: Usa OpenAI GPT para generar subtareas a partir de descripciones complejas.
- **Persistencia**: Las tareas se guardan automáticamente en un archivo JSON (`tasks.json`).
- **Interfaz de línea de comandos**: Menú interactivo para una experiencia de usuario sencilla.
- **Pruebas unitarias**: Cobertura completa con `unittest` para asegurar la calidad del código.

## Tecnologías Utilizadas

- **Lenguaje**: Python 3.x
- **API externa**: OpenAI (para generación de subtareas)
- **Librerías principales**:
  - `openai`: Para interactuar con la API de OpenAI.
  - `python-dotenv`: Para manejar variables de entorno (clave API).
  - `unittest`: Para pruebas unitarias.
- **Otros**: JSON para persistencia de datos.

## Estructura del Proyecto

```
GestorTareas/
├── main.py                 # Punto de entrada de la aplicación (menú interactivo)
├── task_manager.py         # Clase TaskManager y Task para gestión de tareas
├── ai_service.py           # Servicio para integración con OpenAI
├── test_main.py            # Pruebas unitarias para main.py
├── test_task_manager.py    # Pruebas unitarias para TaskManager
├── requirements.txt        # Dependencias del proyecto
├── tasks.json              # Archivo de persistencia (generado automáticamente)
├── .env                    # Variables de entorno (clave API de OpenAI)
├── README.md               # Esta documentación
└── __pycache__/            # Archivos compilados de Python
```

## Instalación

### Prerrequisitos
- Python 3.8 o superior instalado.
- Una cuenta en [OpenAI](https://platform.openai.com/) con una clave API válida.

### Pasos de Instalación
1. **Clona o descarga el proyecto**:
   ```
   git clone <url-del-repositorio>
   cd GestorTareas
   ```

2. **Crea un entorno virtual** (recomendado):
   ```
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En macOS/Linux:
   source .venv/bin/activate
   ```

3. **Instala las dependencias**:
   ```
   pip install -r requirements.txt
   ```

4. **Configura la clave API de OpenAI**:
   - Crea un archivo `.env` en la raíz del proyecto.
   - Agrega tu clave API:
     ```
     OPENAI_API_KEY=tu_clave_api_aqui
     ```
   - Asegúrate de que `.env` esté en `.gitignore` para no subirlo al repositorio.

## Uso

### Ejecutar la Aplicación
1. Activa el entorno virtual (si no lo hiciste).
2. Ejecuta el programa principal:
   ```
   python main.py
   ```

### Menú de Opciones
Al ejecutar, verás un menú con las siguientes opciones:
1. **Añadir tarea**: Agrega una tarea simple.
2. **Añadir tarea compleja (con IA)**: Describe una tarea compleja y la IA la desglosa en subtareas.
3. **Listar tareas**: Muestra todas las tareas con su estado (completada o pendiente).
4. **Marcar tarea como completada**: Marca una tarea por ID como completada.
5. **Eliminar tarea**: Elimina una tarea por ID.
6. **Salir**: Cierra la aplicación.

### Ejemplo de Uso
- Selecciona opción 2: "Añadir tarea compleja (con IA)".
- Ingresa: "Organizar una fiesta de cumpleaños".
- La IA generará subtareas como:
  - Subtarea 1: Enviar invitaciones
  - Subtarea 2: Comprar decoraciones
  - Etc.

## API y Funciones Principales

### task_manager.py
- **Clase Task**: Representa una tarea individual.
  - `__init__(id, description, completed=False)`: Inicializa una tarea.
  - `__str__()`: Devuelve una representación en string (ej. "[✗] 1: Descripción").

- **Clase TaskManager**: Gestiona la colección de tareas.
  - `add_task(description)`: Agrega una nueva tarea.
  - `list_tasks()`: Lista todas las tareas (carga desde JSON si es necesario).
  - `complete_task(id)`: Marca una tarea como completada por ID.
  - `delete_task(id)`: Elimina una tarea por ID.
  - `load_tasks()`: Carga tareas desde `tasks.json`.
  - `save_tasks()`: Guarda tareas en `tasks.json`.

### ai_service.py
- **create_simple_task(description)**: Usa OpenAI para desglosar una descripción en subtareas. Retorna una lista de strings o un mensaje de error.

### main.py
- **print_menu()**: Imprime el menú de opciones.
- **main()**: Bucle principal que maneja la interacción del usuario.

## Pruebas

El proyecto incluye pruebas unitarias para asegurar la funcionalidad.

### Ejecutar Pruebas
- Para TaskManager: `python -m unittest test_task_manager.py`
- Para main.py: `python -m unittest test_main.py`

### Cobertura
- **test_task_manager.py**: Prueba métodos de TaskManager y Task (9 tests).
- **test_main.py**: Prueba el menú y lógica de main.py (9 tests).

Todas las pruebas usan archivos temporales para evitar modificar `tasks.json` real.

## Configuración Avanzada

- **Modelo de OpenAI**: Por defecto usa `gpt-5.4`. Cambia en `ai_service.py` si es necesario.
- **Límites de tokens**: Ajusta `max_tokens` en `ai_service.py` para controlar costos.
- **Persistencia**: Las tareas se guardan en `tasks.json`. Edítalo manualmente si es necesario, pero usa el programa para cambios seguros.

## Contribución

1. Haz un fork del repositorio.
2. Crea una rama para tu feature: `git checkout -b feature/nueva-funcionalidad`.
3. Haz commits descriptivos.
4. Envía un pull request.

### Guías de Contribución
- Sigue PEP 8 para estilo de código.
- Agrega pruebas para nuevas funcionalidades.
- Actualiza esta documentación si cambias la API.

## Licencia

Este proyecto está bajo la Licencia MIT. Consulta `LICENSE` para más detalles (si existe).

## Soporte

- **Issues**: Reporta bugs o solicita features en el repositorio.
- **OpenAI**: Asegúrate de tener créditos en tu cuenta para usar la API.
- **Errores comunes**:
  - "Error code: 429": Quota excedida. Revisa tu plan en OpenAI.
  - "No se ha configurado la clave de API": Verifica `.env`.

¡Disfruta gestionando tus tareas de manera eficiente!