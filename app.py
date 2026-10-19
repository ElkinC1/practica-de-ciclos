import os
import sqlite3
import hashlib
from fastapi import FastAPI

app = FastAPI()

# Vulnerabilidad 4: Llave o secreto hardcodeado en el código fuente
API_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE"

# Vulnerabilidad 1: Conexión a base de datos usando concatenación directa (Riesgo de Inyección SQL)
@app.get("/buscar")
def buscar_usuario(nombre_usuario: str):
    conexion = sqlite3.connect('usuarios.db')
    cursor = conexion.cursor()
    
    # MAL: Inyección SQL directa
    query = "SELECT * FROM usuarios WHERE username = '" + nombre_usuario + "'"
    cursor.execute(query)
    resultado = cursor.fetchall()
    conexion.close()
    return {"resultado": resultado}

# Vulnerabilidad 2: Ejecución de comandos del sistema con entrada de usuario sin sanitizar
@app.get("/ping")
def ping_sistema(ip: str = "127.0.0.1"):
    # MAL: Vulnerable a Command Injection
    resultado = os.popen('ping -c 1 ' + ip).read()
    return {"resultado": resultado}

# Vulnerabilidad 3: Uso de criptografía débil (MD5)
# Vulnerabilidad 3: Uso de criptografía débil (MD5)
@app.get("/encriptar")
def encriptar_password(password: str):
    # MAL: MD5 está obsoleto y no es seguro para manejo de contraseñas
    hash_md5 = hashlib.md5(password.encode(), usedforsecurity=False).hexdigest()
    return {"hash": hash_md5}