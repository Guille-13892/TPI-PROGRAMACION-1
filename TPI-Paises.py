import csv
import os

# --- ARCHIVOS ---

def cargar_paises():
    # Lee el archivo csv y devuelve una lista de diccionarios
    lista_paises = []
    ruta = os.path.join(os.path.dirname(__file__),"paises.csv")
    
    if not os.path.exists(ruta):
        # Crea archivo inicial si no existe
        with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["nombre", "poblacion", "superficie", "continente"])
            escritor.writerow(["Argentina", "45376763", "2780400", "América"])
            escritor.writerow(["Japón", "125800000", "377975", "Asia"])
            escritor.writerow(["Brasil", "213993437", "8515767", "América"])
            escritor.writerow(["Alemania", "83149300", "357022", "Europa"])

    try:
        with open(ruta, mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                try:
                    # Convierte a los tipos de datos requeridos
                    pais = {
                        "nombre": fila["nombre"].strip(),
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"].strip()
                    }
                    if pais["nombre"] != "" and pais["continente"] != "":
                        lista_paises.append(pais)
                except (ValueError, KeyError):
                    print("Aviso: Se omitió una fila con datos inválidos.")
    except Exception:
        print("ERROR al intentar leer el archivo.")
        
    print(f"Exito: Se cargaron {len(lista_paises)} paises correctamente.")
    return lista_paises


def guardar_paises(lista_paises):
    # Guarda la lista actual en el archivo csv
    try:
        ruta_correcta = os.path.join(os.path.dirname(__file__), "paises.csv")
        with open(ruta_correcta, mode="w", newline="", encoding="utf-8") as archivo:
            campos = ["nombre", "poblacion", "superficie", "continente"]
            escritor = csv.DictWriter(archivo, fieldnames=campos)
            escritor.writeheader()
            for p in lista_paises:
                escritor.writerow(p)
        print("Datos guardados en paises.csv")
    except Exception:
        print("ERROR al intentar guardar los datos.")

# --- VALIDACIONES ---

def pedir_entero(mensaje):
    # Pide un numero entero y valida que sea positivo
    while True:
        try:
            num = int(input(mensaje))
            if num >= 0:
                return num
            print("El número debe ser positivo.")
        except ValueError:
            print("ERROR: Debe ingresar un numero entero, porfavor intentelo de nuevo.")

def pedir_texto(mensaje):
    #Cadena de texto validando que no sea vacia
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("ERROR: el campo no puede quedar vacio, porfavor intentelo de nuevo.")

# --- FUNCIONES GENERALES ---

def mostrar_tabla(lista):
    # Imprime los datos tabulados en la consola
    print("\nNombre               | Población    | Superficie (km²) | Continente     ")
    print("-" * 75)
    for p in lista:
        print(f"{p['nombre']:20} | {p['poblacion']:12} | {p['superficie']:16} | {p['continente']:15}")

def agregar_pais(lista):
    print("\n--- NUEVO PAÍS ---")
    nombre = pedir_texto("Nombre del país: ")
    
    # Controla que no esté duplicado
    for p in lista:
        if p["nombre"].lower() == nombre.lower():
            print("El país ya existe en el registro.")
            return

    pob = pedir_entero("Población: ")
    sup = pedir_entero("Superficie en km²: ")
    cont = pedir_texto("Continente: ")

    nuevo = {
            "nombre": nombre,
            "poblacion": pob,  
            "superficie": sup,  
            "continente": cont
    }
    lista.append(nuevo)
    guardar_paises(lista)
    print("País agregado.")

def actualizar_pais(lista):
    print("\n--- MODIFICAR PAÍS ---")
    nombre = pedir_texto("Nombre del país a actualizar: ")
    
    for p in lista:
        if p["nombre"].lower() == nombre.lower():
            print(f"Modificando {p['nombre']}:")
            p["poblacion"] = pedir_entero("Nueva población: ")
            p["superficie"] = pedir_entero("Nueva superficie: ")
            guardar_paises(lista)
            print("País actualizado con éxito.")
            return
            
    print("No se encontró ningún país con ese nombre.")

def buscar_pais(lista):
    print("\n--- BUSCADOR ---")
    busqueda = pedir_texto("Por favor ingrese nombre a buscar: ").lower()
    coincidencias = []
    
    # Coincidencia parcial o exacta
    for p in lista:
        if busqueda in p["nombre"].lower():
            coincidencias.append(p)
            
    if len(coincidencias) > 0:
        mostrar_tabla(coincidencias)
    else:
        print("No se encontraron resultados.")

# --- FILTROS Y ORDENAMIENTOS ---

def filtrar_paises(lista):
    print("\n--- FILTROS ---")
    print("1. Por Continente")
    print("2. Por Rango de población")
    print("3. Por Rango de superficie")
    opc = input("Opción: ")

    filtrados = []
    if opc == "1":
        cont = pedir_texto("Continente a buscar: ").lower()
        for p in lista:
            if p["continente"].lower() == cont:
                filtrados.append(p)
    elif opc == "2":
        min_pob = pedir_entero("Población mínima: ")
        max_pob = pedir_entero("Población máxima: ")
        for p in lista:
            if p["poblacion"] >= min_pob and p["poblacion"] <= max_pob:
                filtrados.append(p)
    elif opc == "3":
        min_sup = pedir_entero("Superficie mínima: ")
        max_sup = pedir_entero("Superficie máxima: ")
        for p in lista:
            if p["superficie"] >= min_sup and p["superficie"] <= max_sup:
                filtrados.append(p)
    else:
        print("Opción no válida.")
        return

    if len(filtrados) > 0:
        mostrar_tabla(filtrados)
    else:
        print("Ningún país cumple con el filtro ingresado.")

def ordenar_paises(lista):
    if len(lista) == 0:
        print("No hay datos cargados.")
        return

    print("\n--- ORDENAR ---")
    print("1. Por Nombre")
    print("2. Por Población")
    print("3. Por Superficie")
    criterio = input("Criterio: ")

    campo = ""
    if criterio == "1":
        campo = "nombre"
    elif criterio == "2":
        campo = "poblacion"
    elif criterio == "3":
        campo = "superficie"
    else:
        print("Opción inválida.")
        return

    print("1. Ascendente")
    print("2. Descendente")
    sentido = input("Orden: ")
    
    descendente = (sentido == "2")

    # Copia la lista original para ordenarla sin romper el archivo csv
    copia = list(lista)
    n = len(copia)

# Ordenamiento 
    for i in range(n):
        for j in range(0, n - i - 1):
            val1 = copia[j][campo]
            val2 = copia[j + 1][campo]

            if campo == "nombre":
                val1 = val1.lower()
                val2 = val2.lower()

            if (not descendente and val1 > val2) or (descendente and val1 < val2):
                auxiliar = copia[j]
                copia[j] = copia[j + 1]
                copia[j + 1] = auxiliar

    mostrar_tabla(copia)

# --- ESTADÍSTICAS ---

def calcular_estadisticas(lista):
    if len(lista) == 0:
        print("No hay datos para estadísticas.")
        return

    print("\n--- INFORME ESTADÍSTICO ---")
    
    p_max = lista[0]
    p_min = lista[0]
    total_pob = 0
    total_sup = 0
    conteo_cont = {}

    # Procesamiento en un solo ciclo para simplificar codigo
    for p in lista:
        if p["poblacion"] > p_max["poblacion"]:
            p_max = p
        if p["poblacion"] < p_min["poblacion"]:
            p_min = p
            
        total_pob += p["poblacion"]
        total_sup += p["superficie"]
        
        # Conteo manual por continente
        c = p["continente"]
        if c in conteo_cont:
            conteo_cont[c] += 1
        else:
            conteo_cont[c] = 1

    prom_pob = total_pob / len(lista)
    prom_sup = total_sup / len(lista)

    print(f"País con mayor población: {p_max['nombre']} ({p_max['poblacion']} hab.)")
    print(f"País con menor población: {p_min['nombre']} ({p_min['poblacion']} hab.)")
    print(f"Promedio de población general: {prom_pob:.2f}")
    print(f"Promedio de superficie general: {prom_sup:.2f} km²")
    print("\nPaíses por continente:")
    for cont in conteo_cont:
        print(f" - {cont}: {conteo_cont[cont]}")

# --- PROGRAMA PRINCIPAL ---

def menu():
    datos = cargar_paises()
    
    ejecutando = True
    while ejecutando:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Agregar país")
        print("2. Actualizar población y superficie")
        print("3. Buscar país por nombre")
        print("4. Filtrar países")
        print("5. Ordenar países")
        print("6. Mostrar estadísticas")
        print("7. Salir")
        
        opc = input("Seleccione opción: ")
        
        if opc == "1":
            agregar_pais(datos)
        elif opc == "2":
            actualizar_pais(datos)
        elif opc == "3":
            buscar_pais(datos)
        elif opc == "4":
            filtrar_paises(datos)
        elif opc == "5":
            ordenar_paises(datos)
        elif opc == "6":
            calcular_estadisticas(datos)
        elif opc == "7":
            print("Saliendo del programa.")
            ejecutando = False
        else:
            print("ERROR: Opcion no valida, por favor intentelo de nuevo.")

if __name__ == "__main__":
    menu()