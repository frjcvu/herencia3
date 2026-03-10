from clases.herencia1.taxi import Taxi 
from clases.herencia1.auto_particular import Autoparticular

def main(): 
    coche = Taxi("123-GTO","Versa",1000,"123-a") 
    print(coche) 
    coche.encender() 
    coche.subirPasajeros() 
    coche.acelerar() 
    coche.frenar() 
    coche.cobrarCuota() 

    ap= Autoparticular("123","frida", 15 ,"mclaren senna", "naranja","gc-360" )
    print(ap)

    ap.subirse()
    ap.arrancarAuto()
    ap.llegardestino()
    ap.bajandoAuto()


if __name__ == '__main__': 
    main()
    