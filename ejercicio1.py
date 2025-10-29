# Ejercicio 1: Suma de los dígitos de un número entero positivo utilizando un enfoque iterativo.
def suma_digitos_iterativa(n):
    suma = 0
    while n > 0:
        suma += n % 10
        n //= 10
    return suma

# Ejemplo de uso
numero = int(input("Ingrese un número entero positivo: "))
print(f"Suma iterativa de los dígitos de {numero}: {suma_digitos_iterativa(numero)}")
