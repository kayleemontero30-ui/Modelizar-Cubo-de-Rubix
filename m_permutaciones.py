import random
import re


def tupla(iterable):
    return tuple(iterable)


def identidad(n):
    return tupla(range(n))


def permutacion_valida(p):
    """
    Comprueba que p sea una permutación válida en formato interno.
    Es decir, debe contener exactamente 0, 1, 2, ..., n-1.
    """
    return sorted(p) == list(range(len(p)))


def leer_permutacion(n=None, mensaje=None):
    """
    Lee una permutación escrita por el usuario usando números del 1 al n.

    Ejemplo:
    Usuario escribe: 2 3 1 4
    Internamente se guarda como: 1 2 0 3
    """

    while True:
        if mensaje is None:
            if n is None:
                mensaje = "Ingrese una permutación: "
            else:
                mensaje = f"Ingrese una permutación de tamaño {n}: "

        texto = input(mensaje)

        nums = list(map(int, re.findall(r"-?\d+", texto)))

        if len(nums) == 0:
            print("Entrada vacía. Ingrese números separados por espacios.")
            continue

        if n is None:
            n = len(nums)

        if len(nums) != n:
            print(f"Por favor, ingrese exactamente {n} números.")
            continue

        # Convertimos de formato humano 1..n a formato interno 0..n-1
        perm = tupla(x - 1 for x in nums)

        if not permutacion_valida(perm):
            print(f"La permutación no es válida. Debe contener exactamente los números del 1 al {n}.")
            continue

        return perm


def mostrar_permutacion(p):
    """
    Muestra la permutación en formato humano, usando 1, 2, ..., n.
    """
    return tupla(x + 1 for x in p)


def componer(p, q):
    """
    Compone dos permutaciones.

    Primero se aplica p, luego q.

    Resultado = q ∘ p
    """
    return tupla(q[p[i]] for i in range(len(p)))


def inversa(p):
    """
    Calcula la inversa de una permutación.
    """
    inv = [0] * len(p)

    for i, value in enumerate(p):
        inv[value] = i

    return tupla(inv)


def permutacion_para_ir_de_a(actual, objetivo):
    """
    Calcula la permutación necesaria para llevar:

        actual ---> objetivo

    Buscamos una permutación s tal que:

        s ∘ actual = objetivo

    Entonces:

        s = objetivo ∘ actual^(-1)
    """
    return componer(inversa(actual), objetivo)


def permutacion_aleatoria(n):
    """
    Genera una permutación aleatoria de tamaño n.
    """
    values = list(range(n))
    random.shuffle(values)
    return tupla(values)


def mostrar_estado(perm_actual):
    """
    Muestra siempre la permutación actual antes del menú.
    """
    print("\n" + "=" * 50)
    print("PERMUTACIÓN ACTUAL:")
    print(mostrar_permutacion(perm_actual))
    print("=" * 50)


def leer_n():
    """
    Lee el tamaño de la permutación.
    """
    while True:
        try:
            n = int(input("Ingrese el tamaño de la permutación (n): "))

            if n < 1:
                print("Por favor, ingrese un número entero positivo.")
                continue

            return n

        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero.")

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

            print("\nPermutación actual antes:")
            print(mostrar_permutacion(perm_actual))

            print("Permutación aplicada:")
            print(mostrar_permutacion(nueva_perm))

            print("Resultado:")
            print(mostrar_permutacion(perm_actual))

            perm_actual = guardar_resultado(resultado, perm_actual)

        elif opcion == "2":
            objetivo = identidad(n)

            perm_necesaria = permutacion_para_ir_de_a(
                perm_actual,
                objetivo
            )

            print("\nPermutación actual:")
            print(mostrar_permutacion(perm_actual))

            print("Identidad:")
            print(mostrar_permutacion(objetivo))

            print("Permutación que hay que aplicar para llegar a la identidad:")
            print(mostrar_permutacion(perm_necesaria))

            resultado = componer(perm_actual, perm_necesaria)
            perm_actual = guardar_resultado(resultado, perm_actual)

            print("Nuevo estado:")
            print(mostrar_permutacion(perm_actual))

        elif opcion == "3":
            objetivo = permutacion_aleatoria(n)

            perm_necesaria = permutacion_para_ir_de_a(
                perm_actual,
                objetivo
            )
            resultado = componer(perm_actual, perm_necesaria)


            print("\nPermutación actual:")
            print(mostrar_permutacion(perm_actual))

            print("Permutación aleatoria generada:")
            print(mostrar_permutacion(objetivo))

            print("Permutación que hay que aplicar para llegar a la aleatoria:")
            print(mostrar_permutacion(perm_necesaria))

            print("Resultado:")
            print(mostrar_permutacion(resultado))

            perm_actual = guardar_resultado(resultado, perm_actual)


        elif opcion == "4":
            print("\nPermutación actual antes de reiniciar:")
            print(mostrar_permutacion(perm_actual))
            perm_actual = perm_inicial

            print("\nSe reinició a la permutación inicial:")
            print(mostrar_permutacion(perm_actual))

        elif opcion == "5":
            nueva_actual = leer_permutacion(
                n,
                mensaje=f"Ingrese la nueva permutación actual de tamaño {n}: "
            )
            print("\nNueva permutación ingresada:")
            print(mostrar_permutacion(nueva_actual))

            perm_actual = guardar_resultado(nueva_actual, perm_actual)

            guardar__inicial = input("\n¿Quieres guardar esta también como nueva permutación inicial? (s/n): ")
            if guardar__inicial.lower() == "s":
                perm_inicial = nueva_actual
                print("Nueva permutación inicial guardada.")

        elif opcion == "6":
            print("Saliendo del programa.")
            break

        else:
            print("Opción no válida. Por favor, seleccione una opción entre 1 y 6.")


menu()