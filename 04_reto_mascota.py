class MascotaVirtual:

    def __init__(self, nombre: str) -> None:
        self.nombre: str = nombre
        self.energia: int = 10

    def jugar(self) -> None:
        self.energia -= 3
        print(f"{self.nombre} jugo, energia actualizada: {self.energia}")

    def dormir(self) -> None:
        self.energia += 5
        print(f"{self.nombre} durmio, energia actualizada: {self.energia}")


mascota = MascotaVirtual("Rocky")

mascota.jugar()
mascota.dormir()