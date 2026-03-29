import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def create_simple_task(description):

    if not client.api_key:
        return [
            "Error: No se ha configurado la clave de API de OpenAI. Por favor, configure la variable de entorno OPENAI_API_KEY."
        ]
    try:

        prompt = f"""Desglosa la siguiente tarea compleja en una lista de 3 a 5 subtareas simples y accionables.
        
        Tarea: {description}
Formato de respuesta:
Subtarea 1: 
Subtarea 2: 
Subtarea 3:
Subtarea 4:
Subtarea 5:

Responde solo con la lista de subtareas, una por linea, empezando cada línea con un guión"""
        

        params = {
            "model": "gpt-5.4",
            "messages": [{"role": "developer", "content": "Eres un asistente que ayuda a desglosar tareas complejas en subtareas simples y accionables."},
                         {"role": "user", "content": prompt}],
            "max_completion_tokens": 150,
            "temperature": 0.7
        }


        response = client.chat.completions.create(**params)

        content =response.choices[0].message.content.strip()

        substasks = []

        for line in content.split("\n"):
            line = line.strip()
            if line and line.startswith("-"):
                substasks.append(line[1:].strip())
                

        return substasks if substasks else ["No se pudieron generar subtareas a partir de la tarea dada."]

    except Exception as e:
        return [f"Error al conectar con OpenAI: {str(e)}"]
