import requests

API_URL = "http://127.0.0.1:5000/api/devices"

def agregar_dispositivo(nombre, rol):
    payload = {"name": nombre, "job": rol}
    response = requests.post(API_URL, json=payload)
    if response.status_code == 201:
        return response.json()
    else:
        print("POST error:", response.text)
        return {"error": response.text}

def listar_dispositivos():
    response = requests.get(API_URL)
    if response.status_code == 200:
        return response.json()
    else:
        print("GET error:", response.text)
        return []

def actualizar_dispositivo(id, nombre, rol):
    payload = {"name": nombre, "job": rol}
    response = requests.put(f"{API_URL}/{id}", json=payload)
    if response.status_code == 200:
        return response.json()
    else:
        print("PUT error:", response.text)
        return {"error": response.text}

def eliminar_dispositivo(id):
    response = requests.delete(f"{API_URL}/{id}")
    if response.status_code == 204:
        return {"status": "Eliminado correctamente"}
    else:
        print("DELETE error:", response.text)
        return {"error": response.text}
