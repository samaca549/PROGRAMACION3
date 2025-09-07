class gato:
    def __init__(self, nombre:str, color:int, edad:int, genero:int):
        self.nombre=nombre
        self.color=color
        self.edad=edad
        self.genero=genero
    def menu():
        print("digite los siguientes datos sobre su gato:")
        nombre=str(input("digite el nombre de su gato"))
        print("de que color es su gato:")
        print("1.blanco")
        print("2.negro")
        print("3.dorado")
        color=int(input("digite solo el numero de la opcion:"))
        while(color<=0 or color>3):
            print("de que color es su gato:")
            print("1.blanco")
            print("2.negro")
            print("3.dorado")
            color=int(input("digite solo el numero de la opcion:"))
        if (color==1):
            color="blanco"
        elif (color==2):
            color="negro"
        elif (color==3):
            color="dorado"
        edad=int(input("digite la edad de su gato:"))
        print("cual es el genero de su gato:")
        print("1.macho")
        print("2.hembra")
        genero=int(input("digite solo el numero de la opcion:"))
        while (genero<=0 or genero>2):
            print("1.macho")
            print("2.hembra")
            genero=int(input("digite solo el numero de la opcion:"))
        if (genero==1):
            genero="macho"
        elif (genero==2):
            genero="hembra"
        return gato(nombre, color, edad, genero)
    def maullar(self):
        return f"el gato {self.nombre} esta maullando"
    
gato1=gato.menu()
print(gato1.maullar())

#ahora el perro
class perro:
    def __init__(self, nombre:str, edad:int, color:str, genero:str):
        self.nombre=nombre
        self.edad=edad
        self.color=color
        self.genero=genero
    def menu():
        x=str(input("digite el nombre del perro:"))
        y=int(input("digite la edad del perro:"))
        print("escoja la opcion del color de su perro:")
        print("1.negro.")
        print("2.blanco.")
        print("3.dorado.")
        z=int(input("digite el valor"))
        while(z<=0 or z>3):
            print("escoja la opcion del color de su perro:")
            print("1.negro.")
            print("2.blanco.")
            print("3.dorado.")
            z=int(input("digite el valor"))
        if (z==1):
            z="negro"
        elif (z==2):
            z="blanco"
        elif (z==3):
            z="dorado"
        print("escoja la opcion del genero de su perro:")
        print("1.macho.")
        print("2.hembra.")
        w=int(input("digite el valor"))
        while(w<=0 or w>3):
            print("escoja la opcion del genero de su perro:")
            print("1.macho.")
            print("2.hembra.")
            w=int(input("digite el valor"))
        if (w==1):
            w="macho"
        elif (w==2):
            w="hembra"
        return perro(x, y, z, w)
    def dato(self):
        return f"el perro {self.nombre}"
perro2=perro.menu()
print(perro2.dato())
    



