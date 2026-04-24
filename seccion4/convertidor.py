# LAB: Variables - Un convertidor simple

millas = 7.38
kilometros = 12.25

# Factores de conversión
millas_a_kilometros = millas * 1.61
kilometros_a_millas = kilometros / 1.61

# Redondeamos a 2 decimales para que se vea mejor con la función round()
print(millas, "millas son", round(millas_a_kilometros, 2), "kilómetros")
print(kilometros, "kilómetros son", round(kilometros_a_millas, 2), "millas")

# LAB: Operadores y expresiones
# Probaremos con x = 1 para ver si la lógica es correcta

x = 1 # Puedes cambiar este valor
x = float(x) # Es buena práctica asegurar que sea decimal

# Escribimos la expresión: y = 3x^3 - 2x^2 + 3x - 1
# Recuerda: el exponente es **
y = 3 * x**3 - 2 * x**2 + 3 * x - 1

print("Para x =", x)
print("El resultado de y es:", y)