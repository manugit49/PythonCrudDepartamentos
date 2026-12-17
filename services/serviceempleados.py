import oracledb
from models.empleado import Empleado 

class ServiceEmpleados:
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle",
                dsn="localhost/xe")

    def getEmpleados(self):
        sql = "select * from EMP"
        cursor = self.connection.cursor()
        cursor.execute(sql)
        lista = []

        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista

    def buscarEmpleado(self, id):
        sql = "select * from EMP where dept_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        row = cursor.fetchone()
        emp = Empleado()
        emp.idempleado = row[0]
        emp.apellido = row[1]
        emp.oficio = row[2]
        emp.salario = row[5]
        emp.departamento = row[7]
        cursor.close()
        return emp

    def getEmpleadosDepartamento(self, iddepartamento):
        sql = "select * from EMP where dept_no = :iddept"
        cursor = self.connection.cursor()
        cursor.execute(sql, (iddepartamento,))
        lista = []

        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista

    def updateIncrementoSalarioOficio(self, oficio, incremento):
        sql = "update EMP set salario = salario + :inc where upper(oficio) = upper(:ofi)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (incremento, oficio))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def getEmpleadosPorOficio(self, oficio):
        sql = "select * from EMP where upper(oficio) = upper(:ofi)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (oficio, ))
        lista = []
        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista
