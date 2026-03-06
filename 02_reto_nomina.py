def calcular_salario_neto(salario_base: float, bonificacion: float = 0.0) -> float:
    descuento = salario_base * 0.08
    salario_neto = salario_base - descuento + bonificacion
    return salario_neto
salario_base = float(input("Ingresa el salario base: "))
bonificacion = float(input("Ingresa la bonificacion (si no tiene, escribe 0): "))
resultado = calcular_salario_neto(salario_base, bonificacion)
print(f"El salario neto es: {resultado}")