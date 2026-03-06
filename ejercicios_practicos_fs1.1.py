def calcular_area_rectangulo (base:float , altura:float ) -> float :
    resultado : float =base*altura       
    return resultado
base=float(input("Ingresa la medida de la base :")) 
altura=float (input("Ingresa la medida de la altura"))
area = calcular_area_rectangulo(base,altura)
print (f"El resultado de su area es : {area}")
