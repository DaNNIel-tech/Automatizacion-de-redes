
import json
from pathlib import Path
from flask import Flask, jsonify, request

app = Flask(__name__)

RUTA_DATOS = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "dispositivos.json"
)


# Cargar dispositivos desde el archivo JSON
def cargar_dispositivos():
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


# Guardar dispositivos en el archivo JSON
def guardar_dispositivos(dispositivos):
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(
            dispositivos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


# Validar los datos recibidos
def validar_datos(datos):
    if not isinstance(datos, dict):
        return jsonify({
            "error": "Formato JSON incorrecto",
            "mensaje": "Se requiere un objeto JSON válido"
        }), 400

    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:
        if campo not in datos:
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"Falta el campo obligatorio: {campo}"
            }), 400

        if not isinstance(datos[campo], str) or not datos[campo].strip():
            return jsonify({
                "error": "Solicitud incorrecta",
                "mensaje": f"El campo {campo} debe contener texto y no puede estar vacío"
            }), 400

    return None


# Respuesta para dispositivos inexistentes
def dispositivo_no_encontrado():
    return jsonify({
        "error": "Dispositivo no encontrado",
        "mensaje": "No existe un dispositivo con el identificador solicitado"
    }), 404


# Página principal de la API
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatización de redes",
        "estado": "Funcionando"
    }), 200


# GET: Consultar todos los dispositivos
@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


# GET: Consultar un dispositivo por ID
@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200

    return dispositivo_no_encontrado()


# POST: Registrar un dispositivo
@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json(silent=True)

    error = validar_datos(nuevo)

    if error is not None:
        return error

    dispositivos = cargar_dispositivos()

    nuevo["id"] = max(
        [d["id"] for d in dispositivos],
        default=0
    ) + 1

    dispositivos.append(nuevo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201


# PUT: Actualizar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)

    error = validar_datos(datos)

    if error is not None:
        return error

    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:

            dispositivo["nombre"] = datos["nombre"]
            dispositivo["tipo"] = datos["tipo"]
            dispositivo["ip"] = datos["ip"]
            dispositivo["estado"] = datos["estado"]

            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200

    return dispositivo_no_encontrado()


# DELETE: Eliminar un dispositivo
@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:

            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente"
            }), 200

    return dispositivo_no_encontrado()


# Error 404: Endpoint inexistente
@app.errorhandler(404)
def ruta_no_encontrada(error):
    return jsonify({
        "error": "Recurso no encontrado",
        "mensaje": "El endpoint solicitado no existe"
    }), 404


# Error 405: Método HTTP no permitido
@app.errorhandler(405)
def metodo_no_permitido(error):
    respuesta = error.get_response()

    respuesta.set_data(app.json.dumps({
        "error": "Método no permitido",
        "mensaje": "El método HTTP utilizado no está permitido en este endpoint"
    }))

    respuesta.content_type = "application/json"

    return respuesta


# Iniciar el servidor Flask
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
