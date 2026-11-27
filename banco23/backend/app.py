from flask import Flask, jsonify, request 
from  flask_cors import CORS
from database import tablas_db, conexion, balance
from datetime import datetime
from decimal import Decimal, InvalidOperation

app = Flask(__name__)
CORS(app)

tablas_db()

@app.route('/api/iniciodb', methods=['GET','POST'])
def iniciodb():
    tablas_db
    return jsonify({"mensaje": "base de datos conectada"})

#----------------- Registro de Cliente -----------------
@app.route("/api/clientes", methods=['POST'])
def registra_cliente():
    datos = request.get_json(silent=True) or {}

    nombre = str(datos.get("Nombre") or "").strip()
    cedula = str(datos.get("Cedula") or "").strip()

    if not nombre or not cedula:
        return jsonify({"error":"Nombre y Cedula son obligatorios"}), 400
    try:
        with conexion() as conex:
            cursor = conex.execute("""
        INSERT INTO Cliente(Nombre, Cedula)
        VLUES(?, ?)
        """, (nombre, cedula))

        ClienteID = cursor.lastrowid
        return jsonify({"mensaje":"Cliente registrado con exito",
                    "Id":ClienteID}), 201
    except Exception:
        app.logger.exception("Error al registrar cliente")
        return jsonify({"error":"No se pudo registrar el cliente"})

@app.route('/', methods=['GET'])
def inicio():
    return jsonify({"mensaje": "Api que funciona correctamente"})

if __name__ == '__main__':
    app.run(host='127.0.0.1', debug=True, port=5000)