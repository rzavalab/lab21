def copiar_archivo_texto(origen, destino):
    try:
        with open(origen, "r", encoding="utf-8") as archivo_origen:
            contenido = archivo_origen.read()

        with open(destino, "w", encoding="utf-8") as archivo_destino:
            archivo_destino.write(contenido)

    except FileNotFoundError:
        print()
    except IOError as e:
        print(e)

copiar_archivo_texto("origen.txt", "copia.txt")