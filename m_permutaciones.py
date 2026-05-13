import random
import re



def tupla(iterable):
    return tuple(iterable)


def identidad(n):
    return tupla(range(n))


def permutacion_valida(p):
    return sorted(p) == list(range(len(p)))


def mostrar_permutacion(p):
    """
    Convierte la permutación interna 0..n-1 a formato humano 1..n.
    """
    return tupla(x + 1 for x in p)



def ciclos_a_permutacion(texto, n=None):

    ciclos_texto = re.findall(r"\(([^()]*)\)", texto)

    if not ciclos_texto:
        raise ValueError("No se encontraron ciclos. Usa formato como (1 3 2)(4 5).")

    sobrante = re.sub(r"\([^()]*\)", "", texto).strip()

    if sobrante != "":
        raise ValueError("Formato no válido. Escribe ciclos como (1 3 2)(4 5).")

    ciclos = []
    usados = set()
    maximo = 0

    for bloque in ciclos_texto:
        nums = list(map(int, re.findall(r"-?\d+", bloque)))

        if len(nums) == 0:
            raise ValueError("Hay un ciclo vacío. Ejemplo válido: (1 2 3).")

        for x in nums:
            if x < 1:
                raise ValueError("Los números de la permutación deben empezar en 1.")

            if x in usados:
                raise ValueError(
                    f"El número {x} aparece más de una vez. "
                    "Los ciclos deben ser disjuntos."
                )

            usados.add(x)
            maximo = max(maximo, x)

        ciclos.append(nums)

    if n is None:
        n = maximo

    for x in usados:
        if x > n:
            raise ValueError(f"El número {x} no puede aparecer porque n = {n}.")

    perm = list(range(n))

    for ciclo in ciclos:
        if len(ciclo) == 1:
            continue

        for i in range(len(ciclo)):
            actual = ciclo[i]
            siguiente = ciclo[(i + 1) % len(ciclo)]

            perm[actual - 1] = siguiente - 1

    return tupla(perm)


def mostrar_ciclos(p):
 
    visitado = [False] * len(p)
    ciclos = []

    for i in range(len(p)):
        if not visitado[i]:
            actual = i
            ciclo = []

            while not visitado[actual]:
                visitado[actual] = True
                ciclo.append(actual + 1)
                actual = p[actual]

            if len(ciclo) > 1:
                ciclos.append("(" + " ".join(map(str, ciclo)) + ")")

    if len(ciclos) == 0:
        return "()"

    return "".join(ciclos)




def leer_permutacion(n=None, mensaje=None):
   

    while True:
        if mensaje is None:
            if n is None:
                mensaje_actual = "Ingrese una permutación: "
            else:
                mensaje_actual = f"Ingrese una permutación de tamaño {n}: "
        else:
            mensaje_actual = mensaje

        texto = input(mensaje_actual).strip()

        if texto == "":
            print("Entrada vacía.")
            print("Puede escribir una permutación como: 2 3 1")
            print("O en ciclos disjuntos como: (1 2 3)")
            continue

        try:
            # Caso 1: ciclos disjuntos
            if "(" in texto or ")" in texto:
                perm = ciclos_a_permutacion(texto, n)

                if not permutacion_valida(perm):
                    print("La permutación no es válida.")
                    continue

                return perm

            # Caso 2: forma lista
            nums = list(map(int, re.findall(r"-?\d+", texto)))

            if len(nums) == 0:
                print("Entrada vacía. Ingrese números separados por espacios.")
                continue

            if n is None:
                tamano = len(nums)
            else:
                tamano = n

            if len(nums) != tamano:
                print(f"Por favor, ingrese exactamente {tamano} números.")
                continue

            # Convertimos de formato humano 1..n a interno 0..n-1
            perm = tupla(x - 1 for x in nums)

            if not permutacion_valida(perm):
                print(f"La permutación no es válida. Debe contener exactamente los números del 1 al {tamano}.")
                continue

            return perm

        except ValueError as error:
            print("Error:", error)


def leer_n():
    while True:
        try:
            n = int(input("Ingrese el tamaño de la permutación (n): "))

            if n < 1:
                print("Por favor, ingrese un número entero positivo.")
                continue

            return n

        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero.")




def componer(p, q):
   

    return tupla(q[p[i]] for i in range(len(p)))


def inversa(p):
    inv = [0] * len(p)

    for i, value in enumerate(p):
        inv[value] = i

    return tupla(inv)


def permutacion_para_ir_de_a(actual, objetivo):
   
    return componer(inversa(actual), objetivo)


def permutacion_aleatoria(n):
    values = list(range(n))
    random.shuffle(values)
    return tupla(values)




def mostrar_estado(perm_actual):
    print("\n" + "=" * 50)
    print("PERMUTACIÓN ACTUAL")
    print("-" * 50)
    print("Forma lista:")
    print(mostrar_permutacion(perm_actual))
    print("Forma ciclos disjuntos:")
    print(mostrar_ciclos(perm_actual))
    print("=" * 50)


def mostrar_resultado(nombre, p):
    print(nombre)
    print("Forma lista:")
    print(mostrar_permutacion(p))
    print("Forma ciclos disjuntos:")
    print(mostrar_ciclos(p))


def guardar_resultado(resultado, perm_actual):
    respuesta = input("\n¿Desea guardar el resultado como nueva permutación actual? (s/n): ")

    if respuesta.lower() == "s":
        print("Resultado guardado como nueva permutación actual.")
        return resultado

    elif respuesta.lower() == "n":
        print("Resultado no guardado. Permutación actual sin cambios.")
        return perm_actual

    else:
        print("Respuesta no válida. Permutación actual sin cambios.")
        return perm_actual



def menu():
    print("\n~~~ PERMUTACIONES SIMPLES ~~~\n")

    n = leer_n()

    perm_actual = leer_permutacion(
        n,
        mensaje=f"Ingrese la permutación inicial de tamaño {n}: "
    )

    perm_inicial = perm_actual

    while True:
        mostrar_estado(perm_actual)

        print("""
~~~ MENÚ DE PERMUTACIONES SIMPLES ~~~

1. Aplicar nueva permutación
2. Llevar la permutación actual a la identidad
3. Generar una permutación aleatoria y llevar la actual a ella
4. Reiniciar la permutación actual a la inicial
5. Elegir nueva permutación actual
6. Salir
""")

        opcion = input("Seleccione una opción (1-6): ")

        if opcion == "1":
            nueva_perm = leer_permutacion(
                n,
                mensaje=f"Ingrese la permutación que desea aplicar de tamaño {n}: "
            )

            resultado = componer(perm_actual, nueva_perm)

            print("\n" + "-" * 50)
            mostrar_resultado("Permutación actual antes:", perm_actual)
            print()
            mostrar_resultado("Permutación aplicada:", nueva_perm)
            print()
            mostrar_resultado("Resultado:", resultado)
            print("-" * 50)

            perm_actual = guardar_resultado(resultado, perm_actual)

        elif opcion == "2":
            objetivo = identidad(n)

            perm_necesaria = permutacion_para_ir_de_a(
                perm_actual,
                objetivo
            )

            resultado = componer(perm_actual, perm_necesaria)

            print("\n" + "-" * 50)
            mostrar_resultado("Permutación actual:", perm_actual)
            print()
            mostrar_resultado("Identidad:", objetivo)
            print()
            mostrar_resultado("Permutación que hay que aplicar para llegar a la identidad:", perm_necesaria)
            print()
            mostrar_resultado("Resultado:", resultado)
            print("-" * 50)

            perm_actual = guardar_resultado(resultado, perm_actual)

        elif opcion == "3":
            objetivo = permutacion_aleatoria(n)

            perm_necesaria = permutacion_para_ir_de_a(
                perm_actual,
                objetivo
            )

            resultado = componer(perm_actual, perm_necesaria)

            print("\n" + "-" * 50)
            mostrar_resultado("Permutación actual:", perm_actual)
            print()
            mostrar_resultado("Permutación aleatoria generada:", objetivo)
            print()
            mostrar_resultado("Permutación que hay que aplicar para llegar a la aleatoria:", perm_necesaria)
            print()
            mostrar_resultado("Resultado:", resultado)
            print("-" * 50)

            perm_actual = guardar_resultado(resultado, perm_actual)

        elif opcion == "4":
            print("\nPermutación actual antes de reiniciar:")
            mostrar_resultado("", perm_actual)

            perm_actual = perm_inicial

            print("\nSe reinició a la permutación inicial:")
            mostrar_resultado("", perm_actual)

        elif opcion == "5":
            nueva_actual = leer_permutacion(
                n,
                mensaje=f"Ingrese la nueva permutación actual de tamaño {n}: "
            )

            print("\nNueva permutación ingresada:")
            mostrar_resultado("", nueva_actual)

            perm_actual = guardar_resultado(nueva_actual, perm_actual)

            guardar_inicial = input("\n¿Quieres guardar esta también como nueva permutación inicial? (s/n): ")

            if guardar_inicial.lower() == "s":
                perm_inicial = nueva_actual
                print("Nueva permutación inicial guardada.")

        elif opcion == "6":
            print("Saliendo del programa.")
            break

        else:
            print("Opción no válida. Por favor, seleccione una opción entre 1 y 6.")


menu()