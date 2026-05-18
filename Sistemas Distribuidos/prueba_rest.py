import requests
import json

BASE_URL = "http://127.0.0.1:8001"

print("=== CREAR 3 TAREAS ===")
tareas_crear = [
    {"titulo": "Hacer tarea 1", "descripcion": "Completar la primera actividad"},
    {"titulo": "Hacer tarea 2", "descripcion": "Completar la segunda actividad"},
    {"titulo": "Hacer tarea 3", "descripcion": "Completar la tercera actividad"}
]

ids_creadas = []
for i, tarea in enumerate(tareas_crear, start=1):
    respuesta = requests.post(f"{BASE_URL}/tareas", json=tarea)
    print(f"\nTarea {i}: {respuesta.status_code}")
    datos = respuesta.json()
    print(json.dumps(datos, indent=2, ensure_ascii=False))
    ids_creadas.append(datos["tarea"]["id"])

print("\n=== LISTAR TODAS LAS TAREAS ===")
respuesta = requests.get(f"{BASE_URL}/tareas")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== OBTENER TAREA POR ID (ID 1) ===")
respuesta = requests.get(f"{BASE_URL}/tareas/1")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== COMPLETAR TAREA (ID 1) ===")
respuesta = requests.put(f"{BASE_URL}/tareas/1")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== ELIMINAR TAREA (ID 2) ===")
respuesta = requests.delete(f"{BASE_URL}/tareas/2")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== LISTAR TAREAS NUEVAMENTE ===")
respuesta = requests.get(f"{BASE_URL}/tareas")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== INTENTO GET CON ID INEXISTENTE (ID 999) ===")
respuesta = requests.get(f"{BASE_URL}/tareas/999")
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))

print("\n=== INTENTO POST SIN TITULO (ERROR 400) ===")
respuesta = requests.post(f"{BASE_URL}/tareas", json={"titulo": "", "descripcion": "Sin titulo"})
print(f"Status: {respuesta.status_code}")
print(json.dumps(respuesta.json(), indent=2, ensure_ascii=False))