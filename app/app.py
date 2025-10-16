from flask import Flask, request, jsonify, render_template
import mysql.connector
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)

# Configuración de la conexión a MySQL
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_HOST', 'db'),
        user=os.getenv('MYSQL_USER', 'root'),
        password=os.getenv('MYSQL_PASSWORD', 'root'),
        database=os.getenv('MYSQL_DATABASE', 'empleados_db')
    )

# Ruta principal - Mostrar todos los empleados
@app.route('/')
def index():
    return render_template('index.html')

# API para obtener todos los empleados
@app.route('/api/empleados', methods=['GET'])
def get_empleados():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM empleados')
    empleados = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(empleados)

# API para obtener un empleado por ID
@app.route('/api/empleados/<int:id>', methods=['GET'])
def get_empleado(id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM empleados WHERE id = %s', (id,))
    empleado = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if empleado:
        return jsonify(empleado)
    return jsonify({"error": "Empleado no encontrado"}), 404

# API para crear un nuevo empleado
@app.route('/api/empleados', methods=['POST'])
def create_empleado():
    if not request.json:
        return jsonify({"error": "Datos no proporcionados"}), 400
    
    nombre = request.json.get('nombre')
    apellido = request.json.get('apellido')
    email = request.json.get('email')
    puesto = request.json.get('puesto')
    
    if not all([nombre, apellido, email, puesto]):
        return jsonify({"error": "Faltan datos requeridos"}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute(
            'INSERT INTO empleados (nombre, apellido, email, puesto) VALUES (%s, %s, %s, %s)',
            (nombre, apellido, email, puesto)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        
        return jsonify({"id": new_id, "message": "Empleado creado exitosamente"}), 201
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({"error": str(e)}), 500

# API para actualizar un empleado
@app.route('/api/empleados/<int:id>', methods=['PUT'])
def update_empleado(id):
    if not request.json:
        return jsonify({"error": "Datos no proporcionados"}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Verificar si el empleado existe
    cursor.execute('SELECT * FROM empleados WHERE id = %s', (id,))
    empleado = cursor.fetchone()
    
    if not empleado:
        cursor.close()
        conn.close()
        return jsonify({"error": "Empleado no encontrado"}), 404
    
    # Actualizar datos
    nombre = request.json.get('nombre', empleado['nombre'])
    apellido = request.json.get('apellido', empleado['apellido'])
    email = request.json.get('email', empleado['email'])
    puesto = request.json.get('puesto', empleado['puesto'])
    
    try:
        cursor.execute(
            'UPDATE empleados SET nombre = %s, apellido = %s, email = %s, puesto = %s WHERE id = %s',
            (nombre, apellido, email, puesto, id)
        )
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"message": "Empleado actualizado exitosamente"})
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({"error": str(e)}), 500

# API para eliminar un empleado
@app.route('/api/empleados/<int:id>', methods=['DELETE'])
def delete_empleado(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Verificar si el empleado existe
    cursor.execute('SELECT * FROM empleados WHERE id = %s', (id,))
    empleado = cursor.fetchone()
    
    if not empleado:
        cursor.close()
        conn.close()
        return jsonify({"error": "Empleado no encontrado"}), 404
    
    try:
        cursor.execute('DELETE FROM empleados WHERE id = %s', (id,))
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"message": "Empleado eliminado exitosamente"})
    except Exception as e:
        conn.rollback()
        cursor.close()
        conn.close()
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)