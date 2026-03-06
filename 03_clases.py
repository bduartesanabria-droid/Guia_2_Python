# molde
class Servidor :
    # constructor
    def__init__(self,nombre:str,ip:str,ram:int):
        self.nombre = nombre
        self.ip = ip
        self.ram = ram
        self.estado = "Apagado"
#instanciacion
server_ventas = Servidor("Ventas-01", "192.168.1.10", 16)
server_bd = Servidor("Database-Main","10.0.0.5", 64)
print(f"{server_ventas.nombre} tiene {server_ventas.ram} GB de RAM")
print(f"{server_bd.nombre} actualmente esta {server_bd.estado}")