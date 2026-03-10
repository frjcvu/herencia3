from clases.herencia2.persona import Persona 
class Autoparticular(Persona):
    def __init__(self, clave, nombre, edad,marca, color, placa ):
        super().__init__(clave, nombre, edad,)
        self.marca=marca
        self.color=color
        self.placa=placa
        
    def  __str__(self):
         return super().__str__() + "" + str(self.marca + ""+ self.color + "" + self.placa ) 
    
    def subirse(self):
        print("subiendo al auto")
        
    def arrancarAuto(self):
        print("encendiendo el auto")
        print("arrancando el auto")
        
    def llegardestino(self):
        print("llegando al destino")
        
    def bajandoAuto(self):
        print("Bajando del auto")