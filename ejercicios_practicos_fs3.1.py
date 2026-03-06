class Vehiculo :

    def __init__(self, marca: str, modelo:str, anio:int):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

carro_toyota = Vehiculo("Toyota","Hilux",2009)  
carro_nissan = Vehiculo("Nissan","Frontier",2011)

print(f"El vehiculo {carro_toyota.marca} es modelo {carro_toyota.modelo} y su año es {carro_toyota.anio}") 
print(f"El vehiculo {carro_nissan.marca} es modelo {carro_nissan.modelo} y su año es {carro_nissan.anio}")