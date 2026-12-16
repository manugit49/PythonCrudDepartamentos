from models.mascota import Mascota

class ServiceMascotas:
    def saludando(self):
        return "Saludando desde el servicio mascotas"

    def getMascota(self):
        #creamos un nuevo objeto de la clase mascota
        mascota = Mascota()
        mascota.nombre = "Flounder"
        mascota.raza = "Pez"
        return mascota

    #Método para devolver muchas mascotas
    def getMuchasMascotas(self):
        listamascotas = []
        gato = Mascota()
        gato.nombre = "Gato con botas"
        gato.raza = "Gato"
        listamascotas.append(gato)
        cangrejo = Mascota()
        cangrejo.nombre = "Necorita"
        cangrejo.raza = "Rojo"
        listamascotas.append(cangrejo)
        tortuga = Mascota()
        tortuga.nombre = "Tortuga"
        tortuga.raza = "Veterana"
        listamascotas.append(tortuga)
        return listamascotas
