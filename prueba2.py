#ejemplo de auto
class carro:
    def __init__(self, marca:str, color:int, año:int, modelo:int):
        self.marca=marca
        self.color=color
        self.año=año
        self.modelo=modelo
    def datos():
        print("digite los siguientes datos de su carro:")
        x=str("digite el modelo de su carro:")
        print("escoja el color de su carro:")
        print("1.blanco")
        print("2.gris")
        print("3.negro")
        print("4.azul")
        y=int(input("digite la opcion:"))
        while (y<=0 or y>4):
            print("escoja el color de su gato:")
            print("1.blanco")
            print("2.gris")
            print("3.negro")
            print("4.azul")
            y=int(input("digite la opcion:"))
        if (y==1):
            y="blanco"
        elif (y==2):
            y="gris"
        elif (y==3):
            y="negro"
        elif (y==4):
            y="azul"
        w=int(input("digite el año de su carro:"))
        print("la marca de carros:")
        print("1.audi")
        print("2.mercedes")
        print("3.chevrolet")
        print("4.renault")
        z=int(input("escoja la opcion de la marca de su carro:"))
        while(z<=0 or  z>4):
            print("la marca de carros:")
            print("1.audi")
            print("2.mercedes")
            print("3.chevrolet")
            print("4.renault")
            z=int(input("escoja la opcion de la marca de su carro:"))
        if (z==1):
            z="audi"
        if (z==2):
            z="mercedes"
        if (z==3):
            z="chevrolet"
        if (z==4):
            z="renault"
        return carro(z, y, w, x)
    def mostrardatos(self):
        return f"el carro de marca {self.marca}, de color {self.color}, de año {self.año} y modelo {self.modelo} "
    def mostrarimpuestos(self):
        return f"su carro debe pagar impuestos"
    
carro1=carro.datos()
print(carro1.mostrardatos())
print(carro1.mostrarimpuestos())


