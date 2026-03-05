class Vehiculo(object): 
    def __init__(self, matricula, modelo, potenciaCV): 
        self.modelo=modelo
        self.matricula = matricula 
        self.potenciaCV=potenciaCV
        
    def __str__(self): 
        return self.matricula + "" + self.modelo + "" + str(self.potenciaCV)
    
    def encender(self): 
        print('encendiendo vehículo...') 
    def acelerar(self): 
        print('Acelerando vehículo...') 
    def frenar(self): 
        print('Frenando vehículo...') 
