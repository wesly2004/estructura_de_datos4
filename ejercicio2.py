# Ejercicio 2: Cálculo del capital acumulado con interés compuesto utilizando un enfoque recursivo.

def capital_final(m, r, n):
    # Caso base
    if n == 0:
        return m
    # Paso recursivo
    else:
        return capital_final(m, r, n - 1) * (1 + r)

# Ejemplo de uso
capital_inicial = 1000
tasa = 0.05  # 5%
años = 3

resultado = capital_final(capital_inicial, tasa, años)
print(f"Capital acumulado después de {años} años: {resultado:.2f}")
