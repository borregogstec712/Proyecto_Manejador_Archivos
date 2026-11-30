##----BIBLIOTECAS----##
from pathlib import Path
from datetime import datetime
import math
import shutil
import string



#-----FUNCIONES RELACIONADAS CON EL MANEJO DE ARCHIVOS-----#


## validarCarpeta(c) -> Verifica que las carpetas existan en la ruta correcta
def validar_carpeta(ruta):  # STATUS: LISTO!
    carpeta = Path(c)
    return carpeta.is_dir()


def obtener_matriz_archivos(ruta):  # STATUS: EN PROGRESO :|
    
    # Obtiene los archivos de una carpeta y su peso
    #-> Actualización: Tambien obtener su ruta absoluta para usarla al agregar los archivos en la nueva carpeta
    #-> Evaluar si conviene usar ultima fecha de modificación para evaluar

    carpeta = Path(ruta)
    matriz = [[] for _ in range(27)]
    

    if not carpeta.exists() or not carpeta.is_dir():
        return "La ruta especificada no existe"

    documentos = []

    for archivo in carpeta.iterdir():
        if archivo.is_file():

            primera_letra = archivo.name[0].upper()
            if not primera_letra.isalpha():
                primera_letra = '#'

            caracteristicas = archivo.stat()
            
            fecha_creacion = datetime.fromtimestamp(caracteristicas.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
            fecha_modificacion = datetime.fromtimestamp(caracteristicas.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            
            grupo_existente = None
            for grupo in documentos:
                if grupo["letra"] == primera_letra:
                    grupo_existente = grupo
                    break
            
            if grupo_existente is None:
                grupo_existente = {
                    "letra": primera_letra,
                    "archivos": []
                }
                documentos.append(grupo_existente)

            grupo_existente["archivos"].append({
                "nombre": archivo.name,
                "ruta_absoluta": str(archivo.resolve()),
                "peso_kb": round(caracteristicas.st_size / 1024, 2),
                "fecha_creacion": fecha_creacion,
                "fecha_modificacion": fecha_modificacion,
                "extension": archivo.suffix
            })
            
    return documentos





def comparar_archivos(archivo_A, archivo_B):    # STATUS: EN PROGRESO :|
    # Agarra dos archivos, que en verdad no son archivos ni nada, son objetos guardados en el diccionario.
    # Esta es la función que no sabe nada, simplemente se le pasan dos objetos, no sabe si son de la misma letra, si tienen el mismo nombre, etc...
    # El proposito de la función es que sea usada por la funcion compararCarpetas(a, b) para ir comparando grupo por grupo de letras, archivo por archivo
    # Lleva acabo dos funciones, si ve que el nombre es diferente, regresa un "False" -> Este false indica que son archivos totalmente diferentes entre si, por lo que no busca hacer un archivo que reconcilie las diferencias ni nada, y regresa un none en el archivo
    # Si ve que el es el mismo nombre entonces entra en la fase de comparación, compara fecha de creación y peso, da prioridad a peso sobre fecha de creación para elegir el archivo que se queda, y por ende el final
    # A futuro, tal vez para el final seria interesante que valide si el archivo es markdown, que son los que me interesan para este proyecto y entonces haga una validación en caso de que el peso del archivo entre en un rengo determinado, para pasar por el archivo y vea si hay cierto nivel de similitud, y escriba un nuevo archivo, claro esto seria solo en casos especificos para mantener el codigo eficiente
    # La función regresa un estatus y un archivo que puede ser combinado con la ruta y el nombre, que es lo mas clave, regresa un diccionario / objeto
    
    if a["nombre"] != b["nombre"] :
        estatus = False
        archivo = None
    else :      # Entra a la fase de comparación

        if a == compararCaracteristicas(a["peso_kb"] , b["peso_kb"]) :
            archivo = a
        else :
            archivo = b

        # Ya no se si hacerlo con puntos, porque mas bien es mejor hacerlo por filtros, por ejemplo si


    return estatus, archivo


def crear_carpeta_final(matriz_final, ruta_a, nombre_nuevo):    # STATUS: FALTANTE :(
    return


def comparar_carpetas(matriz_A, matriz_B):  # STATUS: EN PROGRESO :|

    ### Falta corregir esto, me confundi e hice mal la planeación, tengo que acabar los ciclos, es la parte mas complicada.

    # Lo que este codigo hace es que agarra dos diccionarios(que ya estan organizados por letra),
    # Y luego crea un nuevo diccionario -> que tambien va a estar organozado por letra, donde se van a guardar

    diccionario_final = []   # Crea un diccionario final

    for letraA in a :

        grupo_existente = None
        for grupo in documentos:
            if grupo["letra"] == letraA
                grupo_existente = grupo
                break
        
        if grupo_existente is None:
            grupo_existente = {
                "letra": letraA,
                "archivos": []
            }
            documentos.append(grupo_existente)

        for i in range(len(letraA)) :
            for letraB in b :
                for j in range(len(letraB))
                    estatus = False

                    estatus, archivo = compararArchivos(i, j)

                    if estatus == True :
                    # Aqui deberia entonces de agregar este diccionario/objeto con lo datos, a una letra especifica, que se supone que es en la que estoy, pero copiandolo en el nuevo diccionario final

    return documentos