import numpy as np

def menu():
    print("\nCALCULADORA DE ÁLGEBRA LINEAL (Numpy)")
    print("1) Crear matriz (Manual o Automática)")
    print("2) Suma de matrices (A + B)")
    print("3) Resta de matrices (A - B)")
    print("4) Multiplicación Escalar (A * n)")
    print("5) Producto Matricial (A @ B)")
    print("6) Transpuesta de una matriz")
    print("7) Ver matrices actuales")
    print("0) Salir")
    return input("Seleccione una opción: ")

def crear_matriz_dinamica(nombre):
    print(f"\n--- Configuración de Matriz {nombre} ---")
    r = int(input(f"Cantidad de renglones para {nombre}: "))
    c = int(input(f"Cantidad de columnas para {nombre}: "))
    
    modo = input("¿Desea generar los datos automáticamente? (s/n): ").lower()
    
    if modo == 's':
        # Generación automática con números aleatorios entre 1 y 10
        matriz = np.random.randint(1, 11, size=(r, c))
        print(f"Matriz {nombre} generada aleatoriamente.")
    else:
        # Llenado manual (Basado en tu lógica original)
        elementos = []
        for i in range(r):
            fila = []
            for j in range(c):
                valor = float(input(f"{nombre}[{i}][{j}]: "))
                fila.append(valor)
            elementos.append(fila)
        matriz = np.array(elementos)
    
    return matriz

def main():
    # Inicializamos matrices vacías
    A = None
    B = None
    
    while True:
        opcion = menu()
        
        if opcion == '1':
            A = crear_matriz_dinamica("A")
            B = crear_matriz_dinamica("B")
            print("\nMatriz A:\n", A)
            print("\nMatriz B:\n", B)

        elif opcion == '2':
            if A is not None and B is not None:
                if A.shape == B.shape:
                    # Uso de np.add para el análisis del punto 3
                    print("\nRESULTADO SUMA (A + B):\n", np.add(A, B))
                else:
                    print("\nError: Las matrices deben tener las mismas dimensiones.")
            else:
                print("\nError: Primero debe crear las matrices (Opción 1).")

        elif opcion == '3':
            if A is not None and B is not None:
                if A.shape == B.shape:
                    # Uso de operador - (optimizado)
                    print("\nRESULTADO RESTA (A - B):\n", A - B)
                else:
                    print("\nError: Dimensiones incompatibles.")
            else:
                print("\nError: Cree las matrices primero.")

        elif opcion == '4':
            if A is not None:
                n = float(input("Ingrese el valor escalar: "))
                print(f"\nRESULTADO PRODUCTO ESCALAR ({n} * A):\n", A * n)
            else:
                print("\nError: No hay matriz cargada.")

        elif opcion == '5':
            if A is not None and B is not None:
                # Requisito de Álgebra Lineal: col A == fil B
                if A.shape[1] == B.shape[0]:
                    # El operador @ es la forma más óptima en Python moderno
                    print("\nRESULTADO PRODUCTO MATRICIAL (A @ B):\n", A @ B)
                else:
                    print(f"\nError: Columnas de A ({A.shape[1]}) no coinciden con Filas de B ({B.shape[0]}).")
            else:
                print("\nError: Cree las matrices primero.")

        elif opcion == '6':
            if A is not None:
                print("\nTRANSPUESTA DE A:\n", A.T)
            else:
                print("\nError: No hay matriz cargada.")

        elif opcion == '7':
            if A is not None:
                print("\nMatriz A:\n", A)
                print("\nMatriz B:\n", B)
            else:
                print("\nNo hay matrices en memoria.")

        elif opcion == '0':
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()