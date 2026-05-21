import time
import random

def busqueda_secuencial(arreglo, objetivo):
    """
    Busca un elemento recorriendo el arreglo uno a uno.
    Devuelve la posición si lo encuentra, de lo contrario devuelve -1.
    """
    for i in range(len(arreglo)):
        if arreglo[i] == objetivo:
            return i
    return -1

def busqueda_binaria(arreglo, objetivo):
    """
    Busca un elemento dividiendo el espacio de búsqueda a la mitad.
    El arreglo DEBE estar ordenado. Devuelve la posición o -1.
    """
    inicio = 0
    fin = len(arreglo) - 1
    
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if arreglo[medio] == objetivo:
            return medio
        elif arreglo[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1

def main():
    print("--- Inicializando Estructura de Datos ---")
    print("Generando arreglo de 1,000,000 de elementos aleatorios...")
    
    # Creamos un millón de números aleatorios entre 1 y 2,000,000
    # Se usa set para evitar duplicados y luego se pasa a lista
    arreglo = list(set(random.randint(1, 2000000) for _ in range(1200000)))[:1000000]
    
    # Para la búsqueda binaria y una comparación justa de rendimiento, 
    # ordenamos el arreglo desde el inicio.
    arreglo.sort()
    print("Arreglo generado y ordenado exitosamente.\n")
    
    # Solicitar dato al usuario
    try:
        objetivo = int(input("Ingrese el número entero que desea buscar: "))
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")
        return

    # --- EJECUCIÓN: BÚSQUEDA SECUENCIAL ---
    print("\n[1] Iniciando Búsqueda Secuencial...")
    inicio_tiempo = time.perf_counter()
    pos_secuencial = busqueda_secuencial(arreglo, objetivo)
    fin_tiempo = time.perf_counter()
    tiempo_secuencial = fin_tiempo - inicio_tiempo
    
    if pos_secuencial != -1:
        print(f"-> Resultado: Encontrado en la posición {pos_secuencial}")
    else:
        print("-> Resultado: El número no se encuentra en el arreglo.")
    print(f"-> Tiempo de ejecución: {tiempo_secuencial:.6f} segundos")

    # --- EJECUCIÓN: BÚSQUEDA BINARIA ---
    print("\n[2] Iniciando Búsqueda Binaria...")
    inicio_tiempo = time.perf_counter()
    pos_binaria = busqueda_binaria(arreglo, objetivo)
    fin_tiempo = time.perf_counter()
    tiempo_binaria = fin_tiempo - inicio_tiempo
    
    if pos_binaria != -1:
        print(f"-> Resultado: Encontrado en la posición {pos_binaria}")
    else:
        print("-> Resultado: El número no se encuentra en el arreglo.")
    print(f"-> Tiempo de ejecución: {tiempo_binaria:.6f} segundos")
    
    # --- COMPARATIVA DIRECTA ---
    print("\n" + "="*40)
    if tiempo_binaria > 0:
        factor = tiempo_secuencial / tiempo_binaria
        print(f"La Búsqueda Binaria fue aprox. {factor:.2f} veces más rápida.")
    print("="*40)

if __name__ == "__main__":
    main()