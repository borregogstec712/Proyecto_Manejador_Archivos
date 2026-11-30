from pathlib import Path
from datetime import datetime
import math
import shutil
import string


def obtener_indice_letra(nombre):
    if not nombre:
        return 26
    
    primera_letra = nombre[0].upper()
    if "A" <= primera_letra <= "Z":
        return ord(primera_letra) - 65
    
    return 26


def validar_carpeta(ruta):
    carpeta = Path(ruta)
    return carpeta.is_dir()


def obtener_matriz_archivos(ruta):

    carpeta = Path(ruta)
    matriz = [[] for i in range(27)]  


    if not carpeta.exists() or not carpeta.is_dir(): 
        return "La ruta especificada no existe"


    for archivo in carpeta.iterdir(): 
        if archivo.is_file(): 
            primera_letra = archivo.name[0].upper()

            if primera_letra.isalpha() and "A" <= primera_letra <= "Z" :
                indice = ord(primera_letra) - 65 
            else:
                indice = 26 

            caracteristics = archivo.stat()
            peso_kb = round(caracteristics.st_size / 1024,2)   
            fecha_modificacion = datetime.fromtimestamp(caracteristics.st_mtime).strftime("%Y-%m-%d %H:%M:%S")  
            fecha_modificacion_segundos = caracteristics.st_mtime 

            datos_archivo = [
                archivo.name, 
                str(archivo.resolve()), 
                peso_kb ,
                fecha_modificacion, 
                fecha_modificacion_segundos,
                "y",
                "" , 
            ]
            
            matriz[indice].append(datos_archivo)

    return matriz


def comparar_archivos(archivo_A, archivo_B): 
   
    if archivo_A[0] == archivo_B[0] :
        
        if archivo_A[2] > archivo_B[2] :
            ganador = archivo_A.copy()
            ganador[6] = "GA"
        elif archivo_A[2] < archivo_B[2] :
            ganador = archivo_B.copy()
            ganador[6] = "GB"
        elif archivo_A[2] == archivo_B[2] :
            if archivo_A[4] > archivo_B[4]:
                ganador = archivo_A.copy()
                ganador[6] = "GA"
            elif archivo_A[4] < archivo_B[4] :
                ganador = archivo_B.copy()
                ganador[6] = "GB"
            else: 
                ganador = archivo_A.copy() 
                ganador[6] = "GA"

        return ganador


def comparar_carpetas(matriz_A, matriz_B):

    matriz_final = [[] for i in range(27)] 

    for letra in matriz_A :
        for archivo in letra :
            nombre_archivo_home = archivo[0]
            indice_home = obtener_indice_letra(nombre_archivo_home)

            mejor_archivo = archivo.copy()
            mejor_archivo[6] = "SA"

            for archivo_b in matriz_B[indice_home]:
                if mejor_archivo[0] == archivo_b[0]:
                    mejor_archivo = comparar_archivos(mejor_archivo, archivo_b)

            matriz_final[indice_home].append(mejor_archivo)

    for letra in matriz_B :
        for archivo in letra :
            nombre_archivo_home = archivo[0]
            indice_home = obtener_indice_letra(nombre_archivo_home)
            
            existe = False
            for archivo_f in matriz_final[indice_home]:
                if archivo[0] == archivo_f[0]:
                    existe = True
                    break

            if not existe:
                nuevo_b = archivo.copy()
                nuevo_b[6] = "SB"
                matriz_final[indice_home].append(nuevo_b)

    return matriz_final


def crear_carpeta_final(matriz_final, ruta_a, nombre_nuevo):  
   
    ruta_destino = Path(ruta_a).parent / nombre_nuevo
    ruta_destino.mkdir(parents=True, exist_ok=True)

    for letra in matriz_final:
        for archivo in letra:
            if archivo[5] == "y":
                origen = archivo[1]
                destino = ruta_destino / archivo[0]
                shutil.copy2(origen, destino)  

    print(f"Carpeta '{nombre_nuevo}' creada en: {ruta_destino}")

    return


