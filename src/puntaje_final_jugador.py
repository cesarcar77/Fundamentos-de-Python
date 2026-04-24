# src/puntaje_final_jugador.py

nombre_jugador = "ceasr cardona"
puntos_base = 100
multiplicador = 1.5

# Cálculo con operadores
puntaje_final = puntos_base * multiplicador

# Concatenación de cadenas (f-strings son lo mejor en Python 3)
print(f"Jugador: {nombre_jugador}")
print(f"El puntaje total tras el multiplicador es: {puntaje_final}")

# Si el puntaje es par, darle un bono extra
puntaje = 105
es_par = (puntaje % 2 == 0) 

print(f"¿El puntaje es par? {es_par}")

# PROYECTO: Puntaje Final del Jugador
# Este script integra variables, operadores aritméticos y f-strings.

# 1. Definición de variables (Sección 4)
nombre_jugador = "Aprendiz SENA"
puntos_iniciales = 1500
enemigos_derrotados = 12
bono_por_enemigo = 50.5  # Usamos un flotante (Sección 2)

# 2. Operaciones matemáticas (Sección 3)
# Calculamos el puntaje adicional
puntos_extra = enemigos_derrotados * bono_por_enemigo

# Calculamos el puntaje total
puntaje_total = puntos_iniciales + puntos_extra

# 3. Aplicando lógica de expresiones (Sección 4)
# Supongamos que si el puntaje supera 2000, es un "Rango Pro"
es_pro = puntaje_total > 2000

# 4. Salida formateada (Sección 1 y 2)
print("-" * 30)
print(f"RESUMEN DE PARTIDA")
print("-" * 30)
print(f"Jugador: {nombre_jugador}")
print(f"Puntaje Base: {puntos_iniciales}")
print(f"Puntos por Combate: {puntos_extra}")
print(f"Puntaje Final: {puntaje_total}")
print(f"¿Alcanzó rango Pro?: {es_pro}")
print("-" * 30)