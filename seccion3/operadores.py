# Ejercicio de operadores matemáticos
x = 2
y = 3

# División flotante vs División entera
print("División normal:", y / x)    # Resultado: 1.5
print("División entera:", y // x)   # Resultado: 1 (descarta el decimal)
print("Módulo (residuo):", y % x)   # Resultado: 1 (lo que sobra de la división)
print("Exponente:", y ** x)         # Resultado: 9 (3 al cuadrado)

# --- EJERCICIOS DE LA GUÍA ---

# 1. División normal vs. División entera
# La división normal (/) siempre devuelve un flotante (con decimales)
print(10 / 4)   # Resultado: 2.5

# La división entera (//) trunca el resultado (lo redondea hacia abajo)
print(10 // 4)  # Resultado: 2

# 2. El Módulo (%) - Muy útil para saber si un número es par o impar
# El módulo devuelve el residuo (lo que sobra) de la división
print(10 % 4)   # Resultado: 2 (porque 4 cabe 2 veces en 10 y sobran 2)

# 3. Exponenciación
print(2 ** 3)   # Resultado: 8 (2 elevado a la 3)