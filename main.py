# Repositorio: https://github.com/borregogstec712/Proyecto_Manejador_Archivos
# Como correr el programa: python main.py

##----NOTAS e IDEAS----##
# Considerar hacer control de versiones muy basico?
    #-> Osea que guarde en unos archivos los estados pasados de los archivos???
    #-> Mejor que genere un archivo final y conserve los originales
    #-> Que solo genere un nuevo archivo, que le ponga el nombre en comun y que los pasados los guarde con nombres diferentes basandose en si eran la carpeta 1 o 2
    #-> Inicialmente habia considerado hacer una comparación de archivos directa basandome en el sort que obtenia al ordenas basandome en comparación directa, pero le añade demasiado tiempo, por lo que decidi modificar el algoritmo y mejor hacer una comparación en arbol basandome en las primeras letras y peso, osea, solo se compara el archivo contra el subset de archivos con la misma letra, que este como en arbol, y luego se hace la comparación por nombre y peso, pero no se hace directamente en la lista original

##----REHACER EL PROGRAMA----##
## Estoy pensando hacer el programa, quiero hacer una estructura mas simple, se me estaba ocurriendo algo simple
## que al hacer la comparación de los archivos lo que se guarde sea la ruta correcta al archivo, osea, 
## que se guarde digamos el nombre, osea el nombre del objeto, 
## pero mas importante que se guarde la ruta, ya sea de la carpeta A o B, 
## y que al final, cuando se pase el diccionario o lista con las rutas y nombres y todo eso, 
## simplemente tome el nombre que se cambio y vaya a la carpeta y haga una copia y le asigne el nombre del objeto, 
## puedo hacer estoy muy facil creando una nueva función que imprima y guarde y copie al mismo tiempo. 

## La idea basicamente es que se guarden los metadatos de los archivos de dos carpetas en un diccionario, uno por cada carpeta, y en ellos se guardan los datos de peso y ruta sobre todo --> Funcion obtener_archivos()
## En la misma función se ordenan los diccionarios por letras para poder manejar grandes cantidades de archivos de forma rapida, esta función toma un diccionario y basandose en el nombre del archivo crea un nuevo diccionario basandose en las letras del abecedario y pone adentro los elementos que tienen un nombre que empieza con esa letra
## Lo mas importante es que la función obtenerArchivos() desde el inicio tenga la base creada con todas las letras, y luego simplemente se valida la letra inicial del nombre del archivo y se guarda ahi, asi lo hacemos todo en un paso, a lo mejor hay que hacer una función que tenga una relación entre posición y letra del abecedario
## Una vez que se ordenaron los archivos, hacemos la función de compararAchivos(), que lo que hace es que recibe los dos diccionarios organizados por las letras, y empieza a recorrer letra por letra. Entonces el bucle se ejecuta por bloque por letra, y se guarda en un diccionario tambien separado por letra, antes de todo se verifica el tamaño del diccionario de la letra en ambas listas, y si es cero se esquipa directamente.
## Hay dos funciones, una que es comparar carpeta, y una que va a ser compararArchivos(a, b) , que compara dos archivos, primero su nombre, peso, fecha, etc... y aplica una función de evaluar_similitud(a, b) que si es verdadera se decide que se hacen copias de ambos, y si son similares en fecha y nombre, y peso y todo eso, entonces de crea un nuevo nombre, compararArchivos(a, b) debe de regresar los archivos que se deben de escribir, y que se iguale a una función de actualizar() que imprima en pantalla los archivos que se estan modificando, el nuevo nombre, etc...
## Se busca que la función actualizar() este imprimiendo todos los cambios, aunque tambien seria necesario llevar un contador de archivos modificados, duplicados, etc... que lo deberia de regresar idealmente la función compararCarpetas(a, b)
## La función compararCarpetas(), acepta pues dos carpetas y regresa una nueva con los nuevos objetos y sus referencias a los caminos que se buscan, para que luego la función crearCarpeta() recorra todo ese diccionario final y cree la nueva carpeta con los documentos correspondientes.
## La idea es que las carpetas originales no se toquen para nada, simplemente se usen como referencias y luego se cree la carpeta final basandose en el mapa que se creo.


## Antes de crear la carpeta final, voy a hacer una función de revisarArchivos(), que basicamente recorra cada uno de los documentos, te muestre su nombre, de la comparación de que archivos surgio, y su peso y fecha de creación, y te de la opcion de agregarlo, no agregarlo, pasar al siguiente grupo de letras, o ya finalizar el proceso, manteniendo los cambios nuevos, pero dejando los demas que no se modificaron como y por default y si agregandolos(y/n/s/e)
## El "y" va a ser una propiedad de cada objeto, va a ser "estado" : "y" o "n" ; y es lo que se va a checar cuando se esta creando la carpeta, para ver si el archivo se agrega a la versión final. 
## Al finalizar esto, te pide el nombre para la carpeta, por default elige el nombre de la carpeta A original + la fecha del dia de hoy, de la forma "DocumentosA_AA/AA/AA", asi que puedes darlo enter para guardarlo asi o modificar el nombre,
## La nueva carpeta siempre se guarda en la misma ubicación que las otras dos carpetas, en el mismo nivel/jerarquia
## La función revisarArchivos() solo va a funcionar de forma local


##---- ACTUALIZACIONES 11/29/2026 ----##
## Para cumplir con la rubrica la función obtener_archivos() va a guardar los archivos en una matriz mejor, de 27 columnas, A-Z y #
## Tambien la mayoria de funciones generales de manejo de archivos se van a guardar en un archivo aparte y se va a hacer un import de "gestor_carpetas.py"
## 




##----------------CODIGO----------------##

##----BIBLIOTECAS----##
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


##----FUNCIONES----##
    
# def compararArchivosMD(a, b): --> Asume que ya se sabe que dos archivos md tienen cierto nivel de similitud dentro de un cierto rango definido en una función que valide, en la función compararArchivos(a, b), y en esos casos especificos de coincidencia de al menos el peso en un rango, mas nombre, se entra, y se reconstruye un nuevo archivo

def tamañoCarpeta(c):   # STATUS: LISTO!
    ruta_carpeta = Path("c")
    n = sum(1 for archivo in ruta_carpeta.iterdir() if archivo.is_file())
    return n
    #-> Regresa el numero de archivos en una carpeta


def compararCaracteristicas(a, b):  # STATUS: LISTO!
    if a > b :
        return a 
    elif a < b :
        return b 
    else :
        return a


def revisar_archivos(matriz_final): # STATUS: LISTO!

    # revisar_archivos simplmente te permita cortar en cualquier momento o pasar al siguiente archivo con enter( y dejarlo en "y"), o pasar a la siguiente letra con "s" , y salirte en cualquier momento. 
    # Entonces antes de todo antes de crear la carpeta se le pregunta al usuario si desea checar los archivos, si si, se pasa a revisar_archivos(), y ya te permite cortar cuando quieras, y simplemente actualiza la matriz_final, si no simplmente se hace la copia
    # revisar_archivos simplemente cambia la matriz_final, el apartado de "y" o "n" , que es lo que se analiza para ver si el archivo se incluye o no, y por default viene en "y"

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

def gestionar_historial(modo, texto_registro=""):   # STATUS: LISTO!
    archivo_historial = Path("historial.txt")

    if modo == "r":
        if not archivo_historial.exists():
            print("Error: Esta es la primera ejecución, el archivo no existe, no hay historial aun")
            return

        with open("historial.txt", "r", encoding="utf-8") as archivo :
            print("\n--------HISTORIAL DE EJECUCIONES--------")
            for linea in archivo:
                print(linea.strip())


    elif modo == "a":       # El texto_registro ya debe de estar formateado correctamente antes de pasarse al historial
        with open("historial.txt", "a", encoding="utf-8") as archivo :
            archivo.write(texto_registro + "\n")

    else:
        print("Error: Modo no valido")



##----MAIN----##

def main(): # STATUS: LISTO!
    print("Hola Bienvenido a el comparador de dos carpetas!")


    # Para cumplir con el requisito de el match voy a usar un menu
    flag = True
    while flag == True :
        opcion = int(input("\n-----MENU-----\n1. Crear nueva carpeta\n2. Checar el historial\n3. Salir\nSelecciona una opción: "))


        match opcion :
            case 1: # Crea una nueva carpeta
                # n = int(input("Cuantos archivos deseas comparar? ")) -> A futuro evaluar como poder hacer una función que permita comparar n numero de carpetas
                ruta_A = str(input("carpeta1: "))        # Pide la ruta 1
                ruta_B = str(input("carpeta2: "))        # Pide la ruta 2
                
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

            case 2: # Imprime el historial de versiones pasadas
                gestionar_historial("r")
            case 3: # Salir
                flag = False
                print("Saliste!")

            # case 4: # Si logro hacerlo es para solo comparar los archivos e imprimirlo vaya, sin hacer ninguna copia

            case _:
                print("Elije una opción valida!")

main()