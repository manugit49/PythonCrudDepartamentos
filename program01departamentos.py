from services.servicedepartamentos import ServiceDepartamentos
print("Crud departamentos Oracle")
service = ServiceDepartamentos()
print("1.- Insertar departamento")
print("2.- Eliminar departamento")
print("3.- Modificar departamento")
print("4.- Buscar departamento")
print("5.- Obtener todos los departamentos")
print("Seleccione una opción")
opcion = int(input())
if(opcion == 1):
    #Pedimos el id
    id = int(input("Nuevo id del departamento: "))
    #Pedimos el nombre
    nombre = input("Nombre departamento: ")
    #Pedimos la localidad
    localidad = input("Localidad departamento: ")
    respuesta = service.insertarDepartamento(id, nombre, localidad)
    print(f"Se insertaron {respuesta} departamentos")
elif (opcion == 2):
    #Pedimos el id
    id = int(input("Introduzca id del departamento a eliminar: "))
    respuesta = service.eliminarDepartamento(id)
    print(f"Se eliminaron {respuesta} departamentos")
elif (opcion == 3):
    #Pedimos el id
    id = int(input("Introduzca id del departamento a modificar: "))
    #Pedimos el nombre
    nombre = input("Nuevo nombre del departamento: ")
    #Pedimos la localidad
    localidad = input("Nueva localidad del departamento: ")
    respuesta = service.modificarDepartamento(id, nombre, localidad)
    print(f"Se modificaron {respuesta} departamentos")
elif (opcion == 4):
    #Pedimos el id
    id = int(input("Introduzca el id del departamento a buscar: "))
    departamento = service.buscarDepartamento(id)
    print(f"Id: {departamento.id}, Nombre: {departamento.nombre}, Localidad: {departamento.localidad}")
elif (opcion == 5):
    departamentos = service.obtenerDepartamentos()
    for dept in departamentos:
        print(f"Id: {dept.id}, Nombre: {dept.nombre}, Localidad: {dept.localidad}")
print("Fin de programa")
