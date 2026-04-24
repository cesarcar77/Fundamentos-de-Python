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