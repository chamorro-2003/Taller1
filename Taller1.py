#Taller 1: Casa#
#Definición de clase Casa#
class Casa:
    def __init__(self, color,pisos,ventanas):
        self.color = color
        self.pisos = pisos
        self.ventanas = ventanas
    def mostrar_informacion(self):
        print(f"Color: {self.color}")
        print(f"Pisos: {self.pisos}")
        print(f"Ventanas: {self.ventanas}")
#Creación de un objeto a partir de la clase Casa#
mi_casa = Casa("Azul", "2", "4")
#Uso de un método del objeto#
mi_casa.mostrar_informacion()