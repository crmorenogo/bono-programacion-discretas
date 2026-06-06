# Bono de Programación — Matemáticas Discretas I
**Universidad Nacional de Colombia · 2026-1**  
Cristian Felipe Moreno Gómez · 1007493499 · crmorenogo@unal.edu.co  
Docente: Jhoan Sebastian Tenjo García

Problemas resueltos: **8** (Caminos mínimos en una grilla) y **10** (Inclusión-Exclusión)

---

## Ejecución

No se requieren librerías externas. Solo Python 3.10+.  
`matplotlib` es opcional (solo para la visualización gráfica del Problema 8).

```bash
python problema_8_caminos_grilla.py
python problema_10_inclusion_exclusion.py
```

Al correr cada archivo se ejecutan primero todas las pruebas automáticas y luego entra en un **modo interactivo** donde el usuario puede ingresar sus propios parámetros.

---

## Problema 8 — Caminos mínimos en una grilla

### Descripción matemática

Se cuentan caminos desde `(0,0)` hasta `(a,b)` en una grilla rectangular, moviéndose únicamente hacia la derecha → o hacia arriba ↑. Todo camino mínimo tiene exactamente `a+b` pasos.

### Fórmula

Elegir en cuáles `a` posiciones de los `a+b` pasos se avanza a la derecha determina el camino de forma única:

```
C(a+b, a) = (a+b)! / (a! · b!)
```

La identidad `C(a+b, a) = C(a+b, b)` se verifica automáticamente en las pruebas.

### Algoritmo

Se usa `math.comb(a+b, a)` directamente. Para las extensiones:

**Waypoints obligatorios** — por la regla del producto, se multiplican los caminos entre tramos consecutivos:

```
total = C(d₁) × C(d₂) × ... × C(dₖ₊₁)
```

**Puntos bloqueados** — programación dinámica:

```
dp[x][y] = 0                         si (x,y) está bloqueado
dp[x][y] = dp[x-1][y] + dp[x][y-1]  en otro caso
```

### Funciones

| Función | Descripción |
|---|---|
| `caminos_minimos(a, b)` | Fórmula directa C(a+b, a) |
| `caminos_con_waypoints(a, b, waypoints)` | Principio de multiplicación |
| `caminos_con_bloqueados(a, b, bloqueados)` | Programación dinámica |
| `listar_caminos(a, b)` | Enumera caminos (a+b ≤ 12) |
| `grilla_ascii(a, b, ...)` | Visualización en texto |
| `dibujar_grilla_matplotlib(...)` | **Extensión opcional** — imagen PNG con matplotlib |

### Extensión opcional

`dibujar_grilla_matplotlib` genera un archivo `grilla_camino.png` con la grilla, el camino, waypoints y bloqueados visualizados con colores. Requiere `matplotlib` instalado:

```bash
pip install matplotlib
```

### Eficiencia

| Función | Tiempo | Espacio |
|---|---|---|
| `caminos_minimos` | O(min(a,b)) | O(1) |
| `caminos_con_waypoints` | O(k · min(dᵢ)) | O(1) |
| `caminos_con_bloqueados` | O(a·b) | O(a·b) |
| `listar_caminos` | O(C(a+b,a)) | O(a+b) |

### Ejemplos de entrada / salida

```
caminos_minimos(2, 2)   →  6
caminos_minimos(0, 5)   →  1
caminos_minimos(10, 10) →  184,756
caminos_minimos(50, 50) →  100,891,344,545,564,193,334,812,497,256

caminos_con_waypoints(6, 6, [(2,2),(4,4)]) →  216
caminos_con_bloqueados(4, 4, {(2,2)})      →  34
caminos_con_bloqueados(2, 2, {(1,0),(0,1)}) →  0
```

### Modo interactivo (ejemplo de sesión)

```
Elige opción [1-7]: 1
Ingresa a (columnas): 5
Ingresa b (filas):    3

  C(5+3, 5) = 56 caminos mínimos
```

```
Elige opción [1-7]: 2
Ingresa a (columnas): 6
Ingresa b (filas):    6
Waypoints como 'x1,y1 x2,y2 ...' (vacío = ninguno): 2,2 4,4

  Caminos pasando por [(2, 2), (4, 4)]: 216
```

---

## Problema 10 — Inclusión-Exclusión

### Descripción matemática

Se cuentan funciones sobreyectivas `f: {1..n} → {1..k}`, es decir, funciones en las que todo elemento del codominio tiene al menos una preimagen. El mismo principio aplica a cadenas que usan todos los símbolos del alfabeto, contraseñas con caracteres de cada grupo y números con dígitos obligatorios.

### Fórmula (inclusión-exclusión)

Sea `Aᵢ = "el i-ésimo elemento del codominio no recibe preimagen"`. Por inclusión-exclusión:

```
surj(n,k) = Σⱼ₌₀ᵏ  (-1)ʲ · C(k,j) · (k-j)ⁿ
```

### Algoritmo

La suma alterna `(-1)ʲ · C(k,j) · (k-j)ⁿ` para `j` de 0 a k. Para contraseñas se aplica el mismo principio sobre los grupos, excluyendo subconjuntos de ellos.

### Funciones

| Función | Modelo |
|---|---|
| `sobreyectivas(n, k)` | Funciones sobreyectivas f: {1..n} → {1..k} |
| `cadenas_todos_simbolos(n, k)` | Cadenas de longitud n que usan los k símbolos |
| `contrasenas(longitud, grupos)` | Al menos un carácter de cada grupo |
| `numeros_digitos_obligatorios(n, D)` | Números de n cifras que incluyen todos los dígitos de D |
| `verificar_exhaustivo(n, k)` | **Extensión opcional** — enumeración completa (n≤7, k≤6) |

### Extensión opcional

`verificar_exhaustivo(n, k)` recorre todas las funciones posibles `f: {1..n} → {1..k}` (producto cartesiano) y cuenta las sobreyectivas, comparando el resultado con la fórmula. Útil para validar casos pequeños manualmente:

```
surj(3,2): fórmula=6, exhaustivo=6   OK
surj(4,3): fórmula=36, exhaustivo=36  OK
```

### Tabla surj(n, k)

```
n\k       1       2       3       4       5       6
────────────────────────────────────────────────────
  1       1       0       0       0       0       0
  2       1       2       0       0       0       0
  3       1       6       6       0       0       0
  4       1      14      36      24       0       0
  5       1      30     150     240     120       0
  6       1      62     540    1560    1800     720
```

### Eficiencia

| Función | Complejidad |
|---|---|
| `sobreyectivas(n, k)` | O(k log n) |
| `contrasenas(L, grupos)` | O(2^G), G = número de grupos |
| `numeros_digitos_obligatorios` | O(2^|D|), D = dígitos obligatorios |
| `verificar_exhaustivo(n, k)` | O(k^n) — solo para validación |

### Ejemplos de entrada / salida

```
sobreyectivas(3, 3)  →      6   (= 3! permutaciones)
sobreyectivas(4, 2)  →     14
sobreyectivas(5, 3)  →    150
sobreyectivas(2, 3)  →      0   (imposible: n < k)

contrasenas(8, {"digitos":10, "mayusculas":26, "minusculas":26})
  → 159,655,911,367,680  (73.12% del total)

numeros_digitos_obligatorios(3, {7}) →  252
numeros_digitos_obligatorios(2, set()) →  90  (todos los de 2 cifras)
```

### Modo interactivo (ejemplo de sesión)

```
Elige opción [1-6]: 3
Longitud de la contraseña: 8
Define los grupos. Escribe 'fin' para terminar.
  Nombre del grupo (o 'fin'): digitos
  Tamaño del grupo 'digitos': 10
  Nombre del grupo (o 'fin'): mayusculas
  Tamaño del grupo 'mayusculas': 26
  Nombre del grupo (o 'fin'): fin

  Contraseñas de longitud 8 con todos los grupos:
    Alfabeto total:     36
    Sin restricción:    2,821,109,907,456
    Con todos grupos:   159,655,911,367,680
    Porcentaje:         ...
```

```
Elige opción [1-6]: 5
n (dominio, max 7):   4
k (codominio, max 6): 3

  Resultado por fórmula:     36
  Resultado por enumeración: 36
  Coinciden: Sí
```

---

## Estructura del repositorio

```
.
├── problema_8_caminos_grilla.py       # Problema 8
├── problema_10_inclusion_exclusion.py # Problema 10
└── README.md                          # Este archivo
```

Cada archivo ejecuta pruebas automáticas al correr y luego abre el modo interactivo. No dependen el uno del otro.
