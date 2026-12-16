from services.servicemascotas import ServiceMascotas
print("Probando servicios")
service = ServiceMascotas()
respuesta = service.saludando()
print(respuesta)
mascota = service.getMascota()
print(f"Nombre: {mascota.nombre} - Raza: {mascota.raza}\n\n")
print("***LISTADO DE MASCOTAS***\n")
lista = service.getMuchasMascotas()
for mascota in lista:
    print(f"Nombre: {mascota.nombre} - Raza: {mascota.raza}")
#fin de programa
print("\nFin de programa")