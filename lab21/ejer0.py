import time
import random
import threading
import asyncio
import multiprocessing

def consulta_db(nombre):
    tiempo = random.randint(1, 5)
    print(f"Iniciando {nombre} (tarda {tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre} finalizada")

def usar_hilos():
    print("\ncon hilos")
    inicio = time.time()

    hilos = []
    for i in range(3):
        hilo = threading.Thread(
            target=consulta_db,
            args=(f"Consulta hilo {i+1}",)
        )
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    fin = time.time()
    print(f"Tiempo total (hilos): {round(fin - inicio, 2)} segundos")

async def consulta_db_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"Iniciando {nombre} (tarda {tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre} finalizada")

async def usar_asyncio():
    print("\nAsincronia")
    inicio = time.time()

    tareas = [
        consulta_db_async("Consulta Async 1"),
        consulta_db_async("Consulta Async 2"),
        consulta_db_async("Consulta Async 3")
    ]

    await asyncio.gather(*tareas)

    fin = time.time()
    print(f"Tiempo total (asyncio): {round(fin - inicio, 2)} segundos")

def usar_procesos():
    print("\nconcurrencia")
    inicio = time.time()

    procesos = []
    for i in range(3):
        p = multiprocessing.Process(
            target=consulta_db,
            args=(f"Consulta Proceso {i+1}",)
        )
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    fin = time.time()
    print(f"Tiempo total (procesos): {round(fin - inicio, 2)} segundos")

if __name__ == "__main__":
    usar_hilos()
    asyncio.run(usar_asyncio())
    usar_procesos()
