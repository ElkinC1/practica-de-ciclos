import os
import sqlite3
import subprocess
import hashlib
from fastapi import FastAPI, HTTPException
from passlib.context import CryptContext

import utils.transport
import utils.session
app = FastAPI()

# CORREGIDO (Vulnerabilidad 4): Secreto cargado desde variables de entorno
API_SECRET_KEY = os.getenv("API_SECRET_KEY", "default-secret-key")

# Configuración segura para hash de contraseñas usando bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# CORREGIDO (Vulnerabilidad 1): Consulta parametrizada para evitar Inyección SQL
@app.get("/buscar")
def buscar_usuario(nombre_usuario: str):
    conexion = sqlite3.connect('usuarios.db')
    cursor = conexion.cursor()
    
    query = "SELECT * FROM usuarios WHERE username = ?"
    cursor.execute(query, (nombre_usuario,))
    resultado = cursor.fetchall()
    conexion.close()
    return {"resultado": resultado}

# CORREGIDO (Vulnerabilidad 2): Uso de subprocess con lista de argumentos para evitar Command Injection
@app.get("/ping")
def ping_sistema(ip: str = "127.0.0.1"):
    # Validación básica opcional de formato IP o uso seguro de subprocess
    try:
        resultado = subprocess.check_output(["ping", "-c", "1", ip], universal_newlines=True)
    except subprocess.CalledProcessError:
        resultado = "Error al ejecutar el comando ping."
    return {"resultado": resultado}

# CORREGIDO (Vulnerabilidad 3): Uso de un algoritmo robusto (bcrypt) en lugar de MD5
@app.get("/encriptar")
def encriptar_password(password: str):
    hash_seguro = pwd_context.hash(password)
    return {"hash": hash_seguro}