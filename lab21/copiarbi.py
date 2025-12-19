def copiar_archivo_binario(origen, destino):
    try:
        with open(origen, "rb") as archivo_origen:
            contenido = archivo_origen.read()

        with open(destino, "wb") as archivo_destino:
            archivo_destino.write(contenido)

    except FileNotFoundError:
        print()
    except IOError as e:
        print(e)

copiar_archivo_binario("origenbi.dat", "copiabi.dat")