CREATE DATABASE IF NOT EXISTS empleados_db;
USE empleados_db;

CREATE TABLE IF NOT EXISTS empleados (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    puesto VARCHAR(100) NOT NULL,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insertar algunos datos de ejemplo
INSERT INTO empleados (nombre, apellido, email, puesto) VALUES
('Juan', 'Pérez', 'juan.perez@ejemplo.com', 'Desarrollador'),
('María', 'González', 'maria.gonzalez@ejemplo.com', 'Diseñadora'),
('Carlos', 'Rodríguez', 'carlos.rodriguez@ejemplo.com', 'Gerente de Proyecto'),
('Ana', 'López', 'ana.lopez@ejemplo.com', 'Analista de Datos');