def prim(grafo, inicio):
    visitados = [inicio]
    arbol = []
    costo_total = 0

    print("=== INICIO DEL ALGORITMO DE PRIM ===\n")

    while len(visitados) < len(grafo):

        menor_peso = float('inf')
        origen = None
        destino = None

        # Buscar la arista más barata
        for nodo in visitados:
            for vecino, peso in grafo[nodo].items():

                if vecino not in visitados and peso < menor_peso:
                    menor_peso = peso
                    origen = nodo
                    destino = vecino

        visitados.append(destino)
        arbol.append((origen, destino, menor_peso))
        costo_total += menor_peso

        print(f"Se agrega la arista: {origen} -> {destino}")
        print(f"Peso: {menor_peso}")
        print(f"Nodos visitados: {visitados}\n")

    print("=== ÁRBOL PARCIAL MÍNIMO ===")
    for o, d, p in arbol:
        print(f"{o} -> {d} = {p}")

    print(f"\nCosto total = {costo_total}")


# Grafo de ejemplo
grafo = {
    'A': {'B': 2, 'C': 3},
    'B': {'A': 2, 'C': 1, 'D': 4},
    'C': {'A': 3, 'B': 1, 'D': 5, 'E': 6},
    'D': {'B': 4, 'C': 5, 'E': 2},
    'E': {'C': 6, 'D': 2}
}

prim(grafo, 'A')