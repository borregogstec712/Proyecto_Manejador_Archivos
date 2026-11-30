
from pathlib import Path
from datetime import datetime
import math
import shutil
import string

from gestor_carpetas import (
    validar_carpeta,
    obtener_matriz_archivos,
    comparar_archivos,
    crear_carpeta_final,
    comparar_carpetas
)


def tamañoCarpeta(c): 
    ruta_carpeta = Path("c")
    n = sum(1 for archivo in ruta_carpeta.iterdir() if archivo.is_file())
    return n


def compararCaracteristicas(a, b): 
    if a > b :
        return a 
    elif a < b :
        return b 
    else :
        return a


def revisar_archivos(matriz_final): 

    print("\n--- REVISIÓN DE ARCHIVOS ---")
    print("Controles: [Enter] = Incluir | [n] = Excluir | [s] = Saltar letra | [q] = Salir y guardar\n")

    for letra in matriz_final:
        for archivo in letra:
            info = f"[{archivo[6]}] {archivo[0]} ({archivo[2]} KB | {archivo[3]})"

            while True:
                opcion = input(f"{info} -> ¿Incluir? (Enter/n/s/q): ").strip().lower()

                if opcion in ("", "y"):
                    archivo[5] = "y"
                    break
                elif opcion == "n":
                    archivo[5] = "n"
                    print(f"Excluido: {archivo[0]}")
                    break
                elif opcion == "s":
                    print("Pasando a la siguiente letra")
                    break
                elif opcion == "q":
                    print("Revisión finalizada, guardando cambio")
                    return matriz_final
                else:
                    print("Opción no válida. Usa Enter, 'n', 's' o 'q'.")

            if opcion == "s":
                break

    return matriz_final

def gestionar_historial(modo, texto_registro=""):
    archivo_historial = Path("historial.txt")

    if modo == "r":
        if not archivo_historial.exists():
            print("Error: Esta es la primera ejecución, el archivo no existe, no hay historial aun")
            return

        with open("historial.txt", "r", encoding="utf-8") as archivo :
            print("\n--------HISTORIAL DE EJECUCIONES--------")
            for linea in archivo:
                print(linea.strip())


    elif modo == "a": 
        with open("historial.txt", "a", encoding="utf-8") as archivo :
            archivo.write(texto_registro + "\n")

    else:
        print("Error: Modo no valido")



def main():
    print("Hola Bienvenido a el comparador de dos carpetas!")

    flag = True
    while flag == True :
        opcion = int(input("\n-----MENU-----\n1. Crear nueva carpeta\n2. Checar el historial\n3. Salir\nSelecciona una opción: "))


        match opcion :
            case 1: 
                ruta_A = str(input("carpeta1: "))
                ruta_B = str(input("carpeta2: "))
                
                if (validar_carpeta(ruta_A) and validar_carpeta(ruta_B)) == True :
                    matriz_A = obtener_matriz_archivos(ruta_A)
                    matriz_B = obtener_matriz_archivos(ruta_B)
                    print("Carpetas Validas!")

                    matriz_final = comparar_carpetas(matriz_A, matriz_B)
                    
                    modificar_seleccion_archivos = input("Deseas modificar la selección de archivos? (y/n): ")
                    
                    if modificar_seleccion_archivos == "y" :
                        matriz_final = revisar_archivos(matriz_final)

                    ruta_destino = input("Ruta destino carpeta final: ")
                    nombre_nuevo = input("Nombre Carpeta final: ")

                    crear_carpeta_final(matriz_final, ruta_destino, nombre_nuevo)

                    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    registro = f"[{fecha_actual}] Fusión: '{ruta_A}' + '{ruta_B}' -> Carpeta creada: '{nombre_nuevo}'"
                    gestionar_historial("a", registro)

                else:
                    print("Coloca rutas de carpetas validas!")

            case 2:
                gestionar_historial("r")
            case 3:
                flag = False
                print("Saliste!")
            case _:
                print("Elije una opción valida!")

main()