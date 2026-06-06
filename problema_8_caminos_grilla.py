# Problema 8 — Caminos mínimos en una grilla
# Matemáticas Discretas I — UNAL 2026-1
# Cristian Felipe Moreno Gómez · 1007493499

# ¿Qué se cuenta?
#   Caminos desde (0,0) hasta (a,b) en una grilla rectangular,
#   avanzando únicamente →derecha o ↑arriba.
#
# Fórmula:
#   C(a+b, a) = (a+b)! / (a! · b!)
#   Elegir en cuáles 'a' de los a+b pasos se va hacia la derecha
#   determina el camino de forma única.
#
# Extensiones implementadas:
#   - Waypoints obligatorios: producto de C(dᵢ) entre tramos consecutivos.
#   - Puntos bloqueados: programación dinámica dp[x][y] = dp[x-1][y] + dp[x][y-1].
#   - Listado de caminos para grillas pequeñas.
#   - Visualización ASCII de la grilla.
#   - Dibujo de la grilla y caminos con matplotlib (extensión opcional).

import math
from itertools import islice


def combinaciones(n, r):
    if not (isinstance(n, int) and isinstance(r, int)):
        raise TypeError("n y r deben ser enteros.")
    if n < 0 or r < 0:
        raise ValueError("n y r deben ser >= 0.")
    if r > n:
        raise ValueError(f"r no puede superar n (r={r}, n={n}).")
    return math.comb(n, r)


def caminos_minimos(a, b):
    """Cuenta caminos mínimos de (0,0) a (a,b) usando C(a+b, a)."""
    if not (isinstance(a, int) and isinstance(b, int)):
        raise TypeError("a y b deben ser enteros.")
    if a < 0 or b < 0:
        raise ValueError("a y b deben ser >= 0.")
    return combinaciones(a + b, a)


def caminos_con_waypoints(a, b, waypoints):
    """Regla del producto: multiplica caminos entre waypoints consecutivos."""
    puntos = [(0, 0)] + sorted(waypoints) + [(a, b)]
    for i in range(1, len(puntos)):
        px, py = puntos[i - 1]
        cx, cy = puntos[i]
        if cx < px or cy < py:
            raise ValueError(
                f"El waypoint {puntos[i]} no es alcanzable desde {puntos[i-1]}."
            )
        if cx > a or cy > b:
            raise ValueError(
                f"El waypoint {puntos[i]} está fuera de la grilla {a}×{b}."
            )
    total = 1
    for i in range(1, len(puntos)):
        dx = puntos[i][0] - puntos[i - 1][0]
        dy = puntos[i][1] - puntos[i - 1][1]
        total *= caminos_minimos(dx, dy)
    return total


def caminos_con_bloqueados(a, b, bloqueados):
    """Programación dinámica: dp[x][y] = caminos que llegan a (x,y)."""
    if (0, 0) in bloqueados or (a, b) in bloqueados:
        return 0
    dp = [[0] * (b + 1) for _ in range(a + 1)]
    dp[0][0] = 1
    for x in range(a + 1):
        for y in range(b + 1):
            if (x, y) in bloqueados:
                dp[x][y] = 0
                continue
            if x == 0 and y == 0:
                continue
            desde_izq   = dp[x - 1][y] if x > 0 else 0
            desde_abajo = dp[x][y - 1] if y > 0 else 0
            dp[x][y] = desde_izq + desde_abajo
    return dp[a][b]


def listar_caminos(a, b, limite=20):
    """Genera caminos explícitamente (solo para a+b <= 12)."""
    if a + b > 12:
        raise ValueError("Solo disponible para a+b <= 12.")

    def generar(x, y, camino):
        if x == a and y == b:
            yield list(camino)
            return
        if x < a:
            camino.append((x + 1, y))
            yield from generar(x + 1, y, camino)
            camino.pop()
        if y < b:
            camino.append((x, y + 1))
            yield from generar(x, y + 1, camino)
            camino.pop()

    return list(islice(generar(0, 0, [(0, 0)]), limite))


def grilla_ascii(a, b, camino=None, bloqueados=None, waypoints=None):
    """Visualización en texto plano de la grilla con marcadores."""
    if a > 15 or b > 15:
        return "Grilla demasiado grande para mostrar (máx 15×15)."
    en_camino  = set(camino)    if camino    else set()
    en_bloq    = set(bloqueados) if bloqueados else set()
    en_way     = set(waypoints)  if waypoints  else set()
    lineas = []
    for y in range(b, -1, -1):
        fila = []
        for x in range(a + 1):
            pt = (x, y)
            if   pt == (0, 0): fila.append(" S ")
            elif pt == (a, b): fila.append(" E ")
            elif pt in en_bloq: fila.append("[X]")
            elif pt in en_way:  fila.append("[W]")
            elif pt in en_camino: fila.append(" * ")
            else: fila.append(" · ")
        lineas.append(f"{b - len(lineas):>2} │" + "".join(fila))
    eje_x = "     " + "".join(f"{x:^3}" for x in range(a + 1))
    return eje_x + "\n   " + "───" * (a + 1) + "\n" + "\n".join(lineas)


def dibujar_grilla_matplotlib(a, b, camino=None, bloqueados=None, waypoints=None):
    """
    Extensión opcional: dibuja la grilla y el camino con matplotlib.
    Guarda la imagen como 'grilla_camino.png' en el directorio actual.
    """
    try:
        import matplotlib.pyplot as plt
        import matplotlib.patches as mpatches
    except ImportError:
        print("  [aviso] matplotlib no está instalado; se omite la visualización gráfica.")
        return

    en_camino = set(camino)    if camino    else set()
    en_bloq   = set(bloqueados) if bloqueados else set()
    en_way    = set(waypoints)  if waypoints  else set()

    fig, ax = plt.subplots(figsize=(max(6, a + 1), max(6, b + 1)))
    ax.set_xlim(-0.5, a + 0.5)
    ax.set_ylim(-0.5, b + 0.5)
    ax.set_aspect("equal")
    ax.set_title(f"Grilla {a}×{b} — caminos mínimos", fontsize=13)
    ax.set_xlabel("x  (→ derecha)")
    ax.set_ylabel("y  (↑ arriba)")

    for x in range(a + 1):
        for y in range(b + 1):
            pt = (x, y)
            if pt == (0, 0):
                color = "#4caf50"; label = "S"
            elif pt == (a, b):
                color = "#2196f3"; label = "E"
            elif pt in en_bloq:
                color = "#f44336"; label = "✕"
            elif pt in en_way:
                color = "#ff9800"; label = "W"
            elif pt in en_camino:
                color = "#9c27b0"; label = "●"
            else:
                color = "#e0e0e0"; label = ""
            circ = plt.Circle((x, y), 0.3, color=color, zorder=3)
            ax.add_patch(circ)
            if label:
                ax.text(x, y, label, ha="center", va="center",
                        fontsize=9, fontweight="bold", color="white", zorder=4)

    if camino and len(camino) > 1:
        xs = [p[0] for p in camino]
        ys = [p[1] for p in camino]
        ax.plot(xs, ys, color="#9c27b0", linewidth=2, zorder=2)

    for x in range(a + 1):
        ax.axvline(x, color="#bdbdbd", linewidth=0.5, zorder=1)
    for y in range(b + 1):
        ax.axhline(y, color="#bdbdbd", linewidth=0.5, zorder=1)

    leyenda = [
        mpatches.Patch(color="#4caf50", label="Inicio (S)"),
        mpatches.Patch(color="#2196f3", label="Fin (E)"),
        mpatches.Patch(color="#9c27b0", label="Camino"),
        mpatches.Patch(color="#ff9800", label="Waypoint [W]"),
        mpatches.Patch(color="#f44336", label="Bloqueado [X]"),
    ]
    ax.legend(handles=leyenda, loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig("grilla_camino.png", dpi=120)
    plt.close()
    print("  Imagen guardada como 'grilla_camino.png'.")


def ejecutar_pruebas():
    print("=" * 60)
    print("  Problema 8 — Caminos mínimos en una grilla")
    print("  Matemáticas Discretas I · UNAL 2026-1")
    print("=" * 60)

    print("\n[ Prueba 1 ] Casos base conocidos")
    casos = [(2, 2, 6), (0, 5, 1), (5, 0, 1), (1, 1, 2), (3, 2, 10)]
    for a, b, esp in casos:
        r = caminos_minimos(a, b)
        estado = "OK" if r == esp else "FALLO"
        print(f"    caminos_minimos({a}, {b}) = {r:>6}   esperado {esp}   {estado}")
        assert r == esp

    print("\n[ Prueba 2 ] Simetría C(a+b, a) = C(a+b, b)")
    for a, b in [(3, 5), (4, 4), (10, 7), (6, 2)]:
        assert caminos_minimos(a, b) == caminos_minimos(b, a)
        print(f"    caminos_minimos({a},{b}) = caminos_minimos({b},{a}) = {caminos_minimos(a,b)}")

    print("\n[ Prueba 3 ] Valores grandes")
    for a, b in [(10, 10), (20, 15), (30, 20), (50, 50)]:
        r = caminos_minimos(a, b)
        print(f"    caminos_minimos({a},{b}) = {r:,}")

    print("\n[ Prueba 4 ] Waypoints obligatorios")
    r1 = caminos_con_waypoints(6, 6, [(2, 2), (4, 4)])
    assert r1 == 216
    print(f"    grilla 6×6 con waypoints [(2,2),(4,4)] = {r1}   esperado 216   OK")
    r2 = caminos_con_waypoints(4, 4, [])
    assert r2 == caminos_minimos(4, 4)
    print(f"    sin waypoints = caminos directos       = {r2}   OK")

    print("\n[ Prueba 5 ] Puntos bloqueados (programación dinámica)")
    sin_bloqueo = caminos_minimos(4, 4)
    con_bloqueo = caminos_con_bloqueados(4, 4, {(2, 2)})
    sin_salida  = caminos_con_bloqueados(2, 2, {(1, 0), (0, 1)})
    print(f"    grilla 4×4 sin bloqueos:           {sin_bloqueo}")
    print(f"    grilla 4×4 bloqueando (2,2):        {con_bloqueo}")
    print(f"    grilla 2×2 bloqueando (1,0)(0,1):   {sin_salida}   esperado 0")
    assert sin_bloqueo > con_bloqueo
    assert sin_salida == 0

    print("\n[ Prueba 6 ] Listado de caminos en grilla 2×2")
    caminos = listar_caminos(2, 2)
    assert len(caminos) == 6
    for i, c in enumerate(caminos, 1):
        print(f"    {i}. {' -> '.join(str(p) for p in c)}")

    print("\n[ Prueba 7 ] Visualización ASCII")
    un_camino = listar_caminos(4, 3, limite=1)[0]
    print(grilla_ascii(4, 3, camino=un_camino, bloqueados={(2, 1)}, waypoints=[(3, 2)]))

    print("\n[ Prueba 8 ] Validación de entradas inválidas")
    casos_error = [
        ((-1, 3),  ValueError, "a negativo"),
        ((3, -1),  ValueError, "b negativo"),
        ((2.5, 3), TypeError,  "a flotante"),
    ]
    for args, exc_tipo, desc in casos_error:
        try:
            caminos_minimos(*args)
            print(f"    ERROR: debería fallar con '{desc}'")
        except (ValueError, TypeError) as e:
            print(f"    OK '{desc}': {e}")

    print("\n[ Prueba 9 ] Extensión opcional — dibujo matplotlib")
    un_camino = listar_caminos(4, 3, limite=1)[0]
    dibujar_grilla_matplotlib(
        4, 3,
        camino=un_camino,
        bloqueados={(2, 1)},
        waypoints=[(3, 2)]
    )

    print("\nTodas las pruebas superadas.")


def modo_interactivo():
    print("\n" + "=" * 60)
    print("  Modo interactivo — Caminos mínimos en una grilla")
    print("=" * 60)
    print("Opciones:")
    print("  1. Caminos directos C(a+b, a)")
    print("  2. Caminos con waypoints obligatorios")
    print("  3. Caminos con puntos bloqueados")
    print("  4. Listar caminos (a+b <= 12)")
    print("  5. Visualizar grilla ASCII")
    print("  6. Dibujar grilla con matplotlib (extensión opcional)")
    print("  7. Salir")

    while True:
        print()
        try:
            opcion = input("Elige opción [1-7]: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nHasta luego.")
            break

        if opcion == "7":
            print("Hasta luego.")
            break

        if opcion not in {"1", "2", "3", "4", "5", "6"}:
            print("Opción no reconocida, ingresa un número del 1 al 7.")
            continue

        try:
            a = int(input("Ingresa a (columnas): "))
            b = int(input("Ingresa b (filas):    "))
        except ValueError:
            print("  a y b deben ser enteros.")
            continue

        try:
            if opcion == "1":
                r = caminos_minimos(a, b)
                print(f"\n  C({a}+{b}, {a}) = {r:,} caminos mínimos")

            elif opcion == "2":
                raw = input("Waypoints como 'x1,y1 x2,y2 ...' (vacío = ninguno): ").strip()
                waypoints = []
                if raw:
                    for par in raw.split():
                        partes = par.split(",")
                        if len(partes) != 2:
                            raise ValueError(f"Formato incorrecto en '{par}'.")
                        waypoints.append((int(partes[0]), int(partes[1])))
                r = caminos_con_waypoints(a, b, waypoints)
                print(f"\n  Caminos pasando por {waypoints}: {r:,}")

            elif opcion == "3":
                raw = input("Puntos bloqueados como 'x1,y1 x2,y2 ...' (vacío = ninguno): ").strip()
                bloqueados = set()
                if raw:
                    for par in raw.split():
                        partes = par.split(",")
                        if len(partes) != 2:
                            raise ValueError(f"Formato incorrecto en '{par}'.")
                        bloqueados.add((int(partes[0]), int(partes[1])))
                r = caminos_con_bloqueados(a, b, bloqueados)
                print(f"\n  Caminos evitando {bloqueados}: {r:,}")

            elif opcion == "4":
                try:
                    caminos = listar_caminos(a, b)
                    print(f"\n  {len(caminos)} caminos encontrados:")
                    for i, c in enumerate(caminos, 1):
                        print(f"    {i}. {' -> '.join(str(p) for p in c)}")
                except ValueError as e:
                    print(f"  {e}")

            elif opcion == "5":
                raw_b = input("Puntos bloqueados 'x1,y1 ...' (vacío = ninguno): ").strip()
                raw_w = input("Waypoints 'x1,y1 ...' (vacío = ninguno): ").strip()
                bloqueados = set()
                for par in (raw_b.split() if raw_b else []):
                    ps = par.split(","); bloqueados.add((int(ps[0]), int(ps[1])))
                waypoints = []
                for par in (raw_w.split() if raw_w else []):
                    ps = par.split(","); waypoints.append((int(ps[0]), int(ps[1])))
                camino = listar_caminos(min(a, 12 - b), b, limite=1) if a + b <= 12 else None
                camino = camino[0] if camino else None
                print("\n" + grilla_ascii(a, b, camino=camino,
                                          bloqueados=bloqueados if bloqueados else None,
                                          waypoints=waypoints if waypoints else None))

            elif opcion == "6":
                raw_b = input("Puntos bloqueados 'x1,y1 ...' (vacío = ninguno): ").strip()
                raw_w = input("Waypoints 'x1,y1 ...' (vacío = ninguno): ").strip()
                bloqueados = set()
                for par in (raw_b.split() if raw_b else []):
                    ps = par.split(","); bloqueados.add((int(ps[0]), int(ps[1])))
                waypoints = []
                for par in (raw_w.split() if raw_w else []):
                    ps = par.split(","); waypoints.append((int(ps[0]), int(ps[1])))
                camino = listar_caminos(a, b, limite=1)[0] if a + b <= 12 else None
                dibujar_grilla_matplotlib(
                    a, b,
                    camino=camino,
                    bloqueados=bloqueados if bloqueados else None,
                    waypoints=waypoints if waypoints else None
                )

        except (ValueError, TypeError) as e:
            print(f"  Error: {e}")


# Eficiencia:
#   caminos_minimos       — O(min(a,b)) tiempo, O(1) espacio
#   caminos_con_waypoints — O(k · min(dᵢ)) donde k = número de tramos
#   caminos_con_bloqueados— O(a·b) tiempo y espacio
#   listar_caminos        — O(C(a+b,a)) en tiempo (crece rápido; solo para a+b <= 12)

if __name__ == "__main__":
    ejecutar_pruebas()
    modo_interactivo()
