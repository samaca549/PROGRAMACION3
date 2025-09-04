class Gato:
    def __init__(self, nombre: str, peso: float, años: int, color: str, genero: str):
        self.nombre = nombre
        self.peso = peso
        self.años = años
        self.color = color
        self.genero = genero

    def mostrar_valores(self):
        return f"El nombre de su gato es {self.nombre}, tiene {self.años} años, pesa {self.peso} kg, es de color {self.color}, y su género es {self.genero}"

    def maullar(self):
        return f"El gato {self.nombre} está maullando."


class Perro:
    def __init__(self, nombre: str, raza: str, edad: int, peso: float, color: str):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.peso = peso
        self.color = color

    def mostrar(self):
        return f"El nombre de su perro es {self.nombre}, tiene {self.edad} años, pesa {self.peso} kg, es de color {self.color}, y su raza es {self.raza}"

    def ladrar(self):
        return f"El perro {self.nombre} está ladrando."


# Datos del gato
nombre_gato = input("Digite el nombre del gato: ")
peso_gato = float(input("Digite el peso del gato: "))
años_gato = int(input("Digite los años del gato: "))
color_gato = input("Digite el color del gato: ")
genero_gato = input("Digite el género del gato: ")

gato1 = Gato(nombre_gato, peso_gato, años_gato, color_gato, genero_gato)
print(gato1.mostrar_valores())
print(gato1.maullar())

# Datos del perro
nombre_perro = input("Digite el nombre del perro: ")
peso_perro = float(input("Digite el peso del perro: "))
edad_perro = int(input("Digite los años del perro: "))
color_perro = input("Digite el color del perro: ")
raza_perro = input("Digite la raza del perro: ")

perro1 = Perro(nombre_perro, raza_perro, edad_perro, peso_perro, color_perro)
print(perro1.mostrar())
print(perro1.ladrar())
