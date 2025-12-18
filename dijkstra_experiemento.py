# Forzar UTF-8 en Windows
import sys
sys.stdout.reconfigure(encoding='utf-8')

import random
import heapq
import time
import statistics

# =============================
# Generador de grafos
# =============================
def generar_grafo(num_nodos, max_peso=10):
    grafo = {i: [] for i in range(num_nodos)}

    # Garantizar conectividad
    for i in range(1, num_nodos):
        j = random.randint(0, i - 1)
        peso = random.randint(1, max_peso)
        grafo[i].append((j, peso))
        grafo[j].append((i, peso))

    # Aristas adicionales
    for _ in range(num_nodos):
        u = random.randint(0, num_nodos - 1)
        v = random.randint(0, num_nodos - 1)
        if u != v:
            peso = random.randint(1, max_peso)
            grafo[u].append((v, peso))
            grafo[v].append((u, peso))

    return grafo


# =============================
# Algoritmo de Dijkstra
# =============================
def dijkstra(grafo, origen):
    distancias = {n: float("inf") for n in grafo}
    distancias[origen] = 0

    visitados = set()
    cola = [(0, origen)]
    nodos_explorados = 0

    while cola:
        dist_actual, nodo_actual = heapq.heappop(cola)

        if nodo_actual in visitados:
            continue

        visitados.add(nodo_actual)
        nodos_explorados += 1

        for vecino, peso in grafo[nodo_actual]:
            nueva_dist = dist_actual + peso
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                heapq.heappush(cola, (nueva_dist, vecino))

    return nodos_explorados


# =============================
# Experimento
# =============================
def experimento(num_nodos, repeticiones=20):
    tiempos = []
    explorados = []

    for _ in range(repeticiones):
        grafo = generar_grafo(num_nodos)
        inicio = time.perf_counter()
        nodos = dijkstra(grafo, 0)
        fin = time.perf_counter()

        tiempos.append(fin - inicio)
        explorados.append(nodos)

    return statistics.mean(tiempos), statistics.mean(explorados)


# =============================
# MAIN
# =============================
if __name__ == "__main__":
    tamanios = {
        "Pequeño": 50,
        "Mediano": 300,
        "Grande": 1000
    }

    print("RESULTADOS - DIJKSTRA\n")

    for nombre, n in tamanios.items():
        tiempo, explorados = experimento(n)
        print(f"{nombre} ({n} nodos)")
        print(f"Tiempo promedio: {tiempo:.6f} s")
        print(f"Nodos explorados: {explorados:.0f}\n")
