from services.serviceempleados import ServiceEmpleados
print("Programa empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("2.- Buscar empleado por el ID a insertar")
print("3.- Buscar todos los empleados por su id de departamento")
print("4.- Incrementar salario de los empleados por oficio")
print("5.- Mostrar los empleados por oficio")
print("Seleccione una opción")
opcion = int(input())
if (opcion == 1):
    #Llamamos a la funcion que recoge todos los empleados
    lista = service.getEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
elif (opcion == 2):
    id = int(input("Introduzca el id del empleado a buscar: "))
    #Llamamos a la funcion que recoge todo un empleado pasandole su id
    empleado = service.buscarEmpleado(id)
    print(f"{empleado.idempleado} - {empleado.apellido} - {empleado.oficio} - {empleado.salario} - {empleado.departamento}")
elif (opcion == 3):
    iddept = int(input("Introduzca el id del departamento: "))
    #Llamamos a la funcion que recoge todos los empleados pasandole su numero de departamento
    lista_emp_dept = service.getEmpleadosDepartamento(iddept)
    for emp in lista_emp_dept:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
elif (opcion == 4):
    oficio = input("Introduzca el oficio: ")
    incremento = int(input("Ingrese el incremento: "))
    #Llamamos a la funcion que actualiza el salario todos los empleados pasandole su oficio y el incremento salarial 
    respuesta = service.updateIncrementoSalarioOficio(oficio, incremento)
    print(f"Registros modificados: {respuesta}")
elif (opcion == 5):
    oficio = input("Introduzca el oficio: ")
    #Llamamos a la funcion que recoge todos los empleados pasandole su oficio
    lista_emp_ofi = service.getEmpleadosPorOficio(oficio)
    for emp in lista_emp_ofi:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
print("Fin de programa")
