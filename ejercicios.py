# vehiculo.py

# ==========================================================
# DEFINICIÓN DE LA CLASE (Esta es la parte reutilizable)
# ==========================================================
class Coche:
    """Representa un coche con una marca, modelo y estado de encendido."""
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.encendido = False

    def __str__(self):
        estado = "Encendido" if self.encendido else "Apagado"
        return f"Coche {self.marca} {self.modelo} ({estado})"

    def arrancar(self):
        if not self.encendido:
            print(f"Arrancando el {self.marca} {self.modelo}...")
            self.encendido = True
        else:
            print("El coche ya está encendido.")

# ==========================================================
# CÓDIGO DE DEMOSTRACIÓN (Solo se ejecuta con 'python vehiculo.py')
# ==========================================================
if __name__ == "__main__":
    print("--- DEMOSTRACIÓN DE LA CLASE COCHE ---")

    # 1. Creamos un objeto (instancia) de la clase Coche
    mi_tesla = Coche("Tesla", "Model 3")
    
    # 2. Usamos sus métodos y atributos
    print(mi_tesla)  # Llama a __str__
    mi_tesla.arrancar()
    print(mi_tesla)

    print("\n--- Otro objeto ---")
    mi_ford = Coche("Ford", "Mustang")
    print(mi_ford)