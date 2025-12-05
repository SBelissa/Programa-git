# app.py - Aplicación Flask con registro e inicio de sesión de usuarios


from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)


# Diccionario para almacenar usuarios (temporal, en memoria)
users_db = {}


@app.route('/register', methods=['POST'])
def register():
"""Endpoint para registrar un usuario"""
data = request.get_json()
username = data.get('username')
password = data.get('password')


if username in users_db:
return jsonify({'message': 'Usuario ya existe'}), 400


# Guardar la contraseña cifrada
hashed_password = generate_password_hash(password, method='sha256')
users_db[username] = hashed_password


return jsonify({'message': 'Registro exitoso'}), 201


@app.route('/login', methods=['POST'])
def login():
"""Endpoint para iniciar sesión"""
data = request.get_json()
username = data.get('username')
password = data.get('password')


hashed_password = users_db.get(username)
if not hashed_password:
return jsonify({'message': 'Error en la autenticación'}), 401


if check_password_hash(hashed_password, password):
return jsonify({'message': 'Autenticación satisfactoria'}), 200
else:
return jsonify({'message': 'Error en la autenticación'}), 401


if __name__ == '__main__':
app.run(debug=True)