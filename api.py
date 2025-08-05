from flask import Flask, request, jsonify

app = Flask(__name__)

# Base de datos en memoria
dispositivos = [
    {"id": 1, "name": "Router01", "job": "Core Switch"},
    {"id": 2, "name": "Firewall01", "job": "Security"}
]
next_id = 3

@app.route('/api/devices', methods=['GET'])
def get_devices():
    return jsonify(dispositivos), 200

@app.route('/api/devices', methods=['POST'])
def create_device():
    global next_id
    data = request.json
    new_device = {
        "id": next_id,
        "name": data.get("name"),
        "job": data.get("job")
    }
    dispositivos.append(new_device)
    next_id += 1
    return jsonify(new_device), 201

@app.route('/api/devices/<int:device_id>', methods=['PUT'])
def update_device(device_id):
    data = request.json
    for d in dispositivos:
        if d["id"] == device_id:
            d["name"] = data.get("name", d["name"])
            d["job"] = data.get("job", d["job"])
            return jsonify(d), 200
    return jsonify({"error": "Device not found"}), 404

@app.route('/api/devices/<int:device_id>', methods=['DELETE'])
def delete_device(device_id):
    global dispositivos
    dispositivos = [d for d in dispositivos if d["id"] != device_id]
    return '', 204

if __name__ == '__main__':
    app.run(debug=True, port=5000)
