def es_mayor_de_edad(edad: int) -> bool:
    if edad >= 18:
        return True
    else:
        return False
edad = int(input("Ingresa tu edad: "))
if es_mayor_de_edad(edad):
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")