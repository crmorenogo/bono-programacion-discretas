# Problema 10 — Inclusión-Exclusión para conteos con restricciones
# Matemáticas Discretas I — UNAL 2026-1
# Cristian Felipe Moreno Gómez · 1007493499

# ¿Qué se cuenta?
#   Funciones sobreyectivas f: {1..n} → {1..k}: cada elemento del
#   codominio tiene al menos una preimagen.
#   Misma fórmula aplica a cadenas que usan todos los símbolos,
#   contraseñas con al menos un carácter de cada grupo, y números
#   que contienen ciertos dígitos obligatorios.
#
# Fórmula (inclusión-exclusión):
#   surj(n,k) = Σⱼ₌₀ᵏ  (-1)ʲ · C(k,j) · (k-j)ⁿ
#
# Sea Aᵢ = "el i-ésimo símbolo del codominio no aparece".
#   |A₁ ∪ ... ∪ Aₖ| se calcula por inclusión-exclusión y el
#   complemento da la cuenta buscada.
#
# Extensión opcional implementada:
#   verificar_exhaustivo(n, k) — enumeración completa para n≤7, k≤6.

import math
from itertools import combinations as subcjtos
from itertools import product as producto_cartesiano


def C(n, r):
    if r < 0 or r > n:
        return 0
    return math.comb(n, r)


def sobreyectivas(n, k):
    """
    Cuenta funciones sobreyectivas de {1..n} en {1..k}
    usando el principio de inclusión-exclusión.
    """
    if not (isinstance(n, int) and isinstance(k, int)):
        raise TypeError("n y k deben ser enteros.")
    if n < 0 or k < 0:
        raise ValueError("n y k deben ser >= 0.")
    if k == 0:
        return 1 if n == 0 else 0
    if n < k:
        return 0
    return sum((-1) ** j * C(k, j) * (k - j) ** n for j in range(k + 1))


def cadenas_todos_simbolos(n, k):
    """Cadenas de longitud n sobre alfabeto de tamaño k que usan todos los símbolos."""
    return sobreyectivas(n, k)


def contrasenas(longitud, grupos):
    """
    Contraseñas de la longitud dada que contienen al menos un
    carácter de cada grupo. Usa inclusión-exclusión sobre los grupos.
    """
    if longitud <= 0:
        raise ValueError("La longitud debe ser > 0.")
    if not grupos:
        raise ValueError("Se necesita al menos un grupo de caracteres.")
    tamanios = list(grupos.values())
    N = sum(tamanios)
    G = len(tamanios)
    total = N ** longitud
    validas = 0
    for r in range(G + 1):
        for sub in subcjtos(range(G), r):
            excluidos = sum(tamanios[i] for i in sub)
            restantes = N - excluidos
            validas += (-1) ** r * (restantes ** longitud)
    return {
        "alfabeto_total":   N,
        "sin_restriccion":  total,
        "con_todos_grupos": validas,
        "porcentaje":       round(validas / total * 100, 4) if total > 0 else 0,
    }


def numeros_digitos_obligatorios(n, digitos_obligatorios, base=10):
    """
    Números de n cifras (sin cero inicial) que contienen
    todos los dígitos del conjunto dado.
    """
    if n <= 0:
        raise ValueError("n debe ser > 0.")
    for d in digitos_obligatorios:
        if not (0 <= d < base):
            raise ValueError(f"Dígito {d} inválido para base {base}.")

    def contar_n_cifras(longitud, disponibles):
        if longitud == 0:
            return 1
        primeros = disponibles - {0}
        if not primeros:
            return 0
        return len(primeros) * (len(disponibles) ** (longitud - 1))

    oblig = sorted(digitos_obligatorios)
    total = 0
    for r in range(len(oblig) + 1):
        for sub in subcjtos(oblig, r):
            disponibles = set(range(base)) - set(sub)
            total += (-1) ** r * contar_n_cifras(n, disponibles)
    return total


def verificar_exhaustivo(n, k):
    """
    Extensión opcional: cuenta sobreyectivas por enumeración directa
    y compara con la fórmula. Solo para n <= 7 y k <= 6.
    """
    if n > 7 or k > 6:
        raise ValueError("Enumeración disponible solo para n <= 7 y k <= 6.")
    conteo = sum(
        1
        for f in producto_cartesiano(range(1, k + 1), repeat=n)
        if set(f) == set(range(1, k + 1))
    )
    formula = sobreyectivas(n, k)
    return {
        "formula":    formula,
        "exhaustivo": conteo,
        "coinciden":  formula == conteo,
    }


def ejecutar_pruebas():
    print("=" * 60)
    print("  Problema 10 — Inclusión-Exclusión")
    print("  Matemáticas Discretas I · UNAL 2026-1")
    print("=" * 60)

    print("\n[ Prueba 1 ] Casos base de sobreyectivas")
    casos_base = [(3, 3, 6), (4, 2, 14), (5, 3, 150), (2, 3, 0), (5, 1, 1)]
    for n, k, esperado in casos_base:
        r = sobreyectivas(n, k)
        estado = "OK" if r == esperado else "FALLO"
        print(f"    surj({n},{k}) = {r:>6}   esperado {esperado}   {estado}")
        assert r == esperado

    print("\n[ Prueba 2 ] Verificación exhaustiva vs. fórmula (extensión opcional)")
    pares = [(3, 2), (4, 3), (4, 2), (5, 3), (3, 3)]
    for n, k in pares:
        res = verificar_exhaustivo(n, k)
        estado = "OK" if res["coinciden"] else "FALLO"
        print(
            f"    surj({n},{k}):  fórmula={res['formula']:>6},  "
            f"exhaustivo={res['exhaustivo']:>6}   {estado}"
        )
        assert res["coinciden"]

    print("\n[ Prueba 3 ] Tabla surj(n, k)")
    print("    n\\k " + "".join(f"{k:>8}" for k in range(1, 7)))
    print("    " + "─" * 52)
    for n in range(1, 7):
        fila = f"     {n}  " + "".join(f"{sobreyectivas(n, k):>8}" for k in range(1, 7))
        print(fila)

    print("\n[ Prueba 4 ] Cadenas que usan todos los símbolos")
    for n, k, esp in [(4, 2, 14), (5, 3, 150), (6, 4, 1560)]:
        r = cadenas_todos_simbolos(n, k)
        estado = "OK" if r == esp else "FALLO"
        print(f"    longitud={n}, alfabeto={k} → {r:>6}   esperado {esp}   {estado}")
        assert r == esp

    print("\n[ Prueba 5 ] Contraseñas con grupos de caracteres")
    grupos = {"digitos": 10, "mayusculas": 26, "minusculas": 26}
    for L in [6, 8, 10, 12]:
        r = contrasenas(L, grupos)
        print(f"    longitud {L:>2}: {r['con_todos_grupos']:>25,}   ({r['porcentaje']:.2f}% del total)")

    print("\n[ Prueba 6 ] Un solo grupo — equivalencia sin restricción")
    r = contrasenas(4, {"digitos": 10})
    assert r["con_todos_grupos"] == r["sin_restriccion"]
    print(f"    Un solo grupo: con_todos = sin_restricción = {r['con_todos_grupos']:,}   OK")

    print("\n[ Prueba 7 ] Números con dígitos obligatorios")
    assert numeros_digitos_obligatorios(2, set())   == 90
    assert numeros_digitos_obligatorios(3, {7})     == 252
    print(f"    2 cifras, sin obligatorios: {numeros_digitos_obligatorios(2, set())}   esperado 90")
    print(f"    3 cifras, dígito 7 obl.:   {numeros_digitos_obligatorios(3, {7})}   esperado 252")

    print("\n[ Prueba 8 ] Validación de entradas inválidas")
    casos_error = [
        ((-1, 3), ValueError, "n negativo"),
        ((3, -1), ValueError, "k negativo"),
        (("a", 3), TypeError, "n no entero"),
    ]
    for args, exc_tipo, desc in casos_error:
        try:
            sobreyectivas(*args)
            print(f"    ERROR: debería fallar con '{desc}'")
        except (ValueError, TypeError) as e:
            print(f"    OK '{desc}': {e}")

    print("\nTodas las pruebas superadas.")


def modo_interactivo():
    print("\n" + "=" * 60)
    print("  Modo interactivo — Inclusión-Exclusión")
    print("=" * 60)
    print("Opciones:")
    print("  1. Funciones sobreyectivas surj(n, k)")
    print("  2. Cadenas de longitud n que usan todo el alfabeto")
    print("  3. Contraseñas con al menos un carácter por grupo")
    print("  4. Números de n cifras con dígitos obligatorios")
    print("  5. Verificación exhaustiva surj(n, k) — extensión opcional")
    print("  6. Salir")

    while True:
        print()
        try:
            opcion = input("Elige opción [1-6]: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHasta luego.")
            break

        if opcion == "6":
            print("Hasta luego.")
            break

        if opcion not in {"1", "2", "3", "4", "5"}:
            print("Opción no reconocida, ingresa un número del 1 al 6.")
            continue

        try:
            if opcion == "1":
                n = int(input("n (tamaño del dominio):   "))
                k = int(input("k (tamaño del codominio): "))
                r = sobreyectivas(n, k)
                print(f"\n  surj({n}, {k}) = {r:,}")

            elif opcion == "2":
                n = int(input("Longitud de la cadena n: "))
                k = int(input("Tamaño del alfabeto k:   "))
                r = cadenas_todos_simbolos(n, k)
                print(f"\n  Cadenas de longitud {n} que usan los {k} símbolos: {r:,}")

            elif opcion == "3":
                longitud = int(input("Longitud de la contraseña: "))
                print("Define los grupos (nombre y tamaño). Escribe 'fin' para terminar.")
                grupos = {}
                while True:
                    nombre = input("  Nombre del grupo (o 'fin'): ").strip()
                    if nombre.lower() == "fin":
                        break
                    if not nombre:
                        continue
                    tam = int(input(f"  Tamaño del grupo '{nombre}': "))
                    grupos[nombre] = tam
                if not grupos:
                    print("  Se necesita al menos un grupo.")
                    continue
                r = contrasenas(longitud, grupos)
                print(f"\n  Contraseñas de longitud {longitud} con todos los grupos:")
                print(f"    Alfabeto total:     {r['alfabeto_total']}")
                print(f"    Sin restricción:    {r['sin_restriccion']:,}")
                print(f"    Con todos grupos:   {r['con_todos_grupos']:,}")
                print(f"    Porcentaje:         {r['porcentaje']:.4f}%")

            elif opcion == "4":
                n = int(input("Número de cifras n:              "))
                raw = input("Dígitos obligatorios (ej. 3 7 9, vacío = ninguno): ").strip()
                digitos = set(int(d) for d in raw.split()) if raw else set()
                r = numeros_digitos_obligatorios(n, digitos)
                print(f"\n  Números de {n} cifra(s) con dígitos {digitos}: {r:,}")

            elif opcion == "5":
                n = int(input("n (dominio, max 7):   "))
                k = int(input("k (codominio, max 6): "))
                res = verificar_exhaustivo(n, k)
                print(f"\n  Resultado por fórmula:     {res['formula']:,}")
                print(f"  Resultado por enumeración: {res['exhaustivo']:,}")
                print(f"  Coinciden: {'Sí' if res['coinciden'] else 'No'}")

        except (ValueError, TypeError) as e:
            print(f"  Error: {e}")


# Eficiencia:
#   sobreyectivas(n,k)     — O(k log n): k+1 términos, cada potencia en O(log n)
#   contrasenas(L, grupos) — O(2^G) donde G = número de grupos (≤ 4 en práctica)
#   numeros_digitos_obl.   — O(2^|D|) donde D = dígitos obligatorios
#   verificar_exhaustivo   — O(k^n): solo para validación, no para uso general

if __name__ == "__main__":
    ejecutar_pruebas()
    modo_interactivo()
