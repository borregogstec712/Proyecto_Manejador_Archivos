# Proyecto Manejador Archivos

El programa es un sincronizador de archivos, pensado principalmente para grandes cantidades de documentos `.txt` o Markdown (`.md`).

El programa depende de las bibliotecas `pathlib`, `datetime`, `shutil` y `string`, así como de la biblioteca creada para el propósito del proyecto, `gestor_carpetas.py`.

El programa se ejecuta con “python main.py”, esto despliega un meno con 3 opciones:
    1. Crear nueva carpeta
    2. Checar historial
    3. Salir

La opción número uno es la funcionalidad principal del programa, una vez que se selecciona se le pide al usuario las rutas de dos carpetas, las cuales van a ser comparadas, y se va a crear una nueva carpeta en base a ellas , la cual va buscar evitar la repetición de archivos por medio de diferentes funciones.
Una vez seleccionadas las dos carpetas se le pregunta al usuario si desea modificar la selección de archivos, por default todos los archivos apuntados en la matriz antes de la construcción de la nueva carpeta(el copiado), tienen la opción de “y”, lo que le señala a la función crear_carpeta_final() que copie todos los archivos en la nueva localización(carpeta). Sin embargo el usuario puede entrar en la opción de revisión, la cual llama una función revisar_archivos(), la cual modifica la matriz_final, permitiendo cambiar el parámetro de “y” por un “n”, lo que señala que ese archivo no se debe de construir, ese mini programa de revisión de archivos permite avanzar de archivo por archivo, de letra en letra, o salirse en cualquier momento, y como lleva a cabo los cambios directamente en los objetos que corresponden a los archivos guardados en una matriz ordenada por orden alfabético, esto permite tener un mapa de la carpeta final antes de construir nada, y la construcción de la nueva carpeta solo copia archivos, pero no afecta los archivos originales.

Después de pasar la revisión de archivos(que se pudo haber seleccionado o no), se le pregunta al usuario la ruta destino de la carpeta final, y después de que se selecciona esta y se le da enter, se pide el nombre de la carpeta final, una vez que se da este , se lleva a cabo el proceso de copiado y se crea la carpeta, y también se registra la copia en el archivo de historial.txt, que puede ser leído con la opción número dos del menú.


## Ejecución

El programa se ejecuta con:

```bash
python main.py