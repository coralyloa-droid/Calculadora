# Promedio escolar
# Calculadora de promedio escolar de 3 notas

def calcular_promedio(n1, n2, n3):
    promedio = (n1 + n2 + n3) / 3
    return promedio


# Programa principal
print("=== CALCULADORA DE PROMEDIO ===")

# Variables
nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

# Función
promedio_final = calcular_promedio(nota1, nota2, nota3)

# Resultado
print(f"\nEl promedio final es: {promedio_final:.2f}")

# Estructura de control
if promedio_final >= 70:
    print("Estado: APROBADO")
else:
    print("Estado: REPROBADO")