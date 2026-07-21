# Sistema de Gestión de Datos de Países

### 
* **Institución:** Universidad Tecnológica Nacional (UTN)
* **Carrera:** Tecnicatura Universitaria en Programación a Distancia
* **Materia:** Programación 1
* **Proyecto:** Trabajo Práctico Integrador (TPI)
* **Estudiante:** Guillermo Alejandro Crespo Camacho DNI: 45924437

---

## 📝 Sobre el Proyecto
Este programa surgio como el proyecto integrador para aplicar de forma práctica todo lo aprendido durante mi trayectoria en la UTN. Es una aplicación de consola en Python diseñada para administrar información de países, pensada principalmente para ser ordenada y, sobre todo, segura ante cualquier descuido del usuario al ingresar datos.

Para lograr que la información no se pierda al cerrar la ventana, el sistema se conecta directamente con un archivo de texto plano (`paises.csv`), que actúa como nuestra base de datos permanente en el disco.

### ¿Cómo está estructurado el código?
* **Modularización:** El programa está dividido en funciones independientes donde cada una tiene una sola tarea clara (como dar de alta, buscar o filtrar). Esto hace que el código sea limpio y fácil de mantener.
* **Estructura en memoria:** Para manipular los datos de forma rápida mientras el programa corre, se utiliza una lista principal que guarda diccionarios adentro. Cada país es un diccionario con sus claves fijas (`nombre`, `poblacion`, `superficie` y `continente`).
* **Intercambio Manual:** Para ordenar la información a gusto del usuario, se programó un algoritmo secuencial de intercambio de registros sin depender de herramientas externas complejas.
* **Control de errores:** Se incluyeron bloques `try/except` específicos para asegurar que el programa no "explote" ni tire líneas de error en rojo si alguien tipea letras en los campos numéricos por accidente.

---

## Qué se puede hacer en el Menú
1. **Agregar país:** Registra un país nuevo controlando que no se repitan nombres y que no queden campos vacíos.
2. **Actualizar población y superficie:** Modifica los números de un país que ya existe en la lista.
3. **Buscar país por nombre:** Un buscador flexible que encuentra coincidencias escribiendo el nombre entero o solo una parte.
4. **Filtrar países:** Permite aislar datos eligiendo un continente específico o definiendo rangos de números (mínimos y máximos).
5. **Ordenar países:** Acomoda la vista por orden alfabético o numérico, dándole la opción al usuario de elegir si quiere ver el orden de menor a mayor (ascendente) o de mayor a menor (descendente).
6. **Mostrar estadísticas:** Despliega un informe rápido con promedios generales de población y superficie, los países extremos y cuántos registros hay por continente.
7. **Salir:** Cierra la consola de forma segura guardando todo en el archivo de texto.

---

## Cómo ejecutar el programa en tu computadora

### Requisitos
* Tener instalado **Python 3.x**.
* Descargar los archivos `TPI-Paises.py` y `paises.csv` y dejarlos juntos en la misma carpeta.

### Pasos para correrlo
1. Abra la terminal de comandos o consola (CMD) en la carpeta donde guardó los archivos.
2. Escriba el siguiente comando y presione Enter:
   ```bash
   python TPI-Paises.py
   ```

---

## Ejemplos reales de cómo responde la consola

### 1. Mensaje de carga inicial (Éxito)
Al abrir el programa, este lee el archivo de texto en un segundo, calcula la cantidad de datos en tiempo real y avisa el éxito antes de mostrar las opciones:
```text
Exito: Se cargaron 3 paises correctamente.

=== MENÚ PRINCIPAL ===
1. Agregar país
2. Actualizar población y superficie
...
Seleccione opción:
```

### 2. Vista del Informe Estadístico (Opción 6)
**Ingreso del usuario:** `6`  
**Respuesta del sistema:**
```text
--- INFORME ESTADÍSTICO ---
País con mayor población: Japón (125800000 hab.)
País con menor población: Argentina (45376763 hab.)
Promedio de población general: 61725375.33
Promedio de superficie general: 3891380.67 km²

Países por continente:
 - América: 2
 - Asia: 1
 - Europa: 1
```

### 3. Prueba de control ante errores de tipeo
Si al agregar un país escribimos letras en el casillero de la población, el sistema intercepta el error, avisa el fallo y vuelve a preguntar de forma prolija sin colgarse:
```text
Nombre del país: Venezuela
Población: asdasd
ERROR: Debe ingresar un numero entero, porfavor intentelo de nuevo.
Población: 
```

---

## Enlaces
* **Repositorio Público de GitHub:** [https://github.com/Guille-13892/TPI-PROGRAMACION-1]
* **Video Explicativo Individual (10-15 min):** [https://www.youtube.com/watch?v=zhQPc0DVnB8]
