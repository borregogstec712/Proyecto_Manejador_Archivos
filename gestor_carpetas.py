##----BIBLIOTECAS----##
from pathlib import Path
from datetime import datetime
import math
import shutil
import string



#-----FUNCIONES RELACIONADAS CON EL MANEJO DE ARCHIVOS-----#

# Función que me permite sacar el infice directo de una letra para la funcióm comparar_carpetas()
def obtener_indice_letra(nombre): # STATUS: LISTO!
    if not nombre:
        return 26
    
    primera_letra = nombre[0].upper()
    if "A" <= primera_letra <= "Z":
        return ord(primera_letra) - 65
    
    return 26


## validarCarpeta(c) -> Verifica que las carpetas existan en la ruta correcta
def validar_carpeta(ruta):  # STATUS: LISTO!
    carpeta = Path(ruta)
    return carpeta.is_dir()


def obtener_matriz_archivos(ruta):  # STATUS: LISTO!
    
    # Obtiene los archivos de una carpeta y su peso
    #-> Actualización: Tambien obtener su ruta absoluta para usarla al agregar los archivos en la nueva carpeta
    #-> Evaluar si conviene usar ultima fecha de modificación para evaluar

    carpeta = Path(ruta)
    matriz = [[] for i in range(27)]    # A-Z , es 0-25, y # es 26 ; son 27 totales


    if not carpeta.exists() or not carpeta.is_dir():    # Es una verificación extra aunque ya se haya verificado previamente
        return "La ruta especificada no existe"


    for archivo in carpeta.iterdir():   # Itera por cada uno de los elementos dentro de la carpeta
        if archivo.is_file():   # Verifica que el elemento sea un archivo y no una carpeta
            primera_letra = archivo.name[0].upper()

            if primera_letra.isalpha() and "A" <= primera_letra <= "Z" :
                indice = ord(primera_letra) - 65    # ord convierte el string en su numero ASCII, como la "A" vale 66, si la letra es mayor que A o igual, nos va a dar el valor del indice
            else:
                indice = 26     # En caso de que el valor sea mayor que Z se pone en la categoria especial "#"

            caracteristics = archivo.stat()
            peso_kb = round(caracteristics.st_size / 1024,2)    # El tamaño que regresa originalmente .st_size esta en bytes por lo que se debe de convertir
            fecha_modificacion = datetime.fromtimestamp(caracteristics.st_mtime).strftime("%Y-%m-%d %H:%M:%S")      # Convierte la fecha de modificación, que viene en segundos, a una fecha real y strftime le da un formato legible
            fecha_modificacion_segundos = caracteristics.st_mtime   # Guardo la fecha en segundo especificamente para hacer la comparación de fecha de origen mas facil al comparar archivos

            datos_archivo = [
                archivo.name, 
                str(archivo.resolve()), # .resolve() da la ruta completa de archivo
                peso_kb ,
                fecha_modificacion, 
                fecha_modificacion_segundos,
                "y", # Se pone yes por defecto para la función de revisión, antes de construir la lista, lo que permite elegir si el archivo se incluye o no
                "" , # Es un espacio que se queda vacio para que la funcion de comparación evalue si gano A o B ; Esto es vital al dar la información final, de cuantos de los documentos vienen de A y cuantos de B
            ]
            
            matriz[indice].append(datos_archivo)

    return matriz


def comparar_archivos(archivo_A, archivo_B):    # STATUS: LISTO!
    # Agarra dos archivos, que en verdad no son archivos ni nada, son objetos guardados en el diccionario.
    # Esta es la función que no sabe nada, simplemente se le pasan dos objetos, no sabe si son de la misma letra, si tienen el mismo nombre, etc...
    # El proposito de la función es que sea usada por la funcion compararCarpetas(a, b) para ir comparando grupo por grupo de letras, archivo por archivo
    # Lleva acabo dos funciones, si ve que el nombre es diferente, regresa un "False" -> Este false indica que son archivos totalmente diferentes entre si, por lo que no busca hacer un archivo que reconcilie las diferencias ni nada, y regresa un none en el archivo
    # Si ve que el es el mismo nombre entonces entra en la fase de comparación, compara fecha de creación y peso, da prioridad a peso sobre fecha de creación para elegir el archivo que se queda, y por ende el final
    # A futuro, tal vez para el final seria interesante que valide si el archivo es markdown, que son los que me interesan para este proyecto y entonces haga una validación en caso de que el peso del archivo entre en un rengo determinado, para pasar por el archivo y vea si hay cierto nivel de similitud, y escriba un nuevo archivo, claro esto seria solo en casos especificos para mantener el codigo eficiente
    # La función regresa un estatus y un archivo que puede ser combinado con la ruta y el nombre, que es lo mas clave, regresa un diccionario / objeto
    
    # ACTUALIZACIÓN 29-11-2026:
    # Decidi mejor hacer la comparación general directa en la función comparar_carpetas y usar la función de comparar_archivos solo cuando se que el nombre es exactamente el mismo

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
                ganador = archivo_A.copy()  # Asumo que el archivo es el mismo y uso A
                ganador[6] = "GA"

        return ganador


def comparar_carpetas(matriz_A, matriz_B):  # STATUS: LISTO!

    # Este codigo lo que hace es que compara dos matrices de las dos carpetas, para armar una matriz final que tenga todos los punteros de que archivos se usan, para que al construir la carpeta se base en eso
    # Se empieza con los archivos de matriz_A , se checa la primera letra del nombre, se hace upper, y luego se entra a esa sección de la matriz_B
    # Ya ahi se empieza a comparar archivo por archivo para haber si hay coincidencias de nombre
    # Empieza con una variable llamada mejor_archivo, que es una lista
    # Y se empieza a comparar por nombre contra todos los archivos del mismo grupo de letra
    # Si no se encuentra ninguna coincidencia, simplemente se hace un append en la seccion de la letra correcta de la matriz_final, y se appende ese objeto del archivo
    # Si si se encuentra un objeto con el mismo nombre, entonces se llama a la función comparar_archivos(), y se obtiene un objeto final, que se vuelve el mejor_archivo nuevo, y sigue el ciclo
    # Esto se hace con el objetivo de ver si no es que se repite el mismo archivo varias veces en la misma carpeta, y asi se sigue evaluando , solo hasta el final se hace append al mejor_archivo final
    # Entonces el algoritmo se basa siempre en la primera letra del nombre del archivo, en vez de irse en orden alfabetico, haciendo el codigo mas eficiente
    # Se hace un doble recorrido, primero se compara la matriz_A contra matriz_B y luego matriz_B contra matriz_A , evitando que me falten archivos

    matriz_final = [[] for i in range(27)]    # A-Z , es 0-25, y # es 26 ; son 27 totales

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


def crear_carpeta_final(matriz_final, ruta_a, nombre_nuevo):    # STATUS: LISTO!
    # Se recorre toda la matriz final, por letra y por archivo
    # Luego crea una carpeta de destino en la carpeta padre del archivo actual
    # y luego checa para cada archivo si es que tiene la etiqueta "y", y si si crea una ruta de destino juntando la ruta_destino y el nombre, para poder hacer la copia de ese archivo a esa ruta especifica
    # Lo poderoso de este approach es que funciona con solo un objeto en forma de matriz que te permite modificar todo antes de hacer cualquier modificacion, y siempre se crea una nueva carpeta
    
    ruta_destino = Path(ruta_a).parent / nombre_nuevo
    ruta_destino.mkdir(parents=True, exist_ok=True)

    for letra in matriz_final:
        for archivo in letra:
            if archivo[5] == "y":
                origen = archivo[1]
                destino = ruta_destino / archivo[0]
                shutil.copy2(origen, destino)   # shutil2 conserva los metadatos originales al hacer la copia en vez de los del momento en el que se corre el script

    print(f"Carpeta '{nombre_nuevo}' creada en: {ruta_destino}")

    return


