from services.serviceempleados import ServiceEmpleados
print("Programa empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("2.- Buscar empleado por el ID a insertar")
print("3.- Buscar todos los empleados por su id de departamento")
print("Seleccione una opción")
opcion = int(input())
if (opcion == 1):
    lista = service.getEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
elif (opcion == 2):
    id = int(input("Introduzca el id del empleado a buscar: "))
    empleado = service.buscarEmpleado(id)
    print(f"{empleado.idempleado} - {empleado.apellido} - {empleado.oficio} - {empleado.salario} - {empleado.departamento}")
elif (opcion == 3):
    iddept = int(input("Introduzca el id del departamento: "))
    lista_emp_dept = service.getEmpleadosDepartamento(iddept)
    for emp in lista_emp_dept:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")
print("Fin de programa")
