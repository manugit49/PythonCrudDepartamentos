import oracledb

class ServiceDepartamentos:
    def __init__(self):
        self.connection = oracledb.connect(user="system",password="oracle"
            ,dsn="localhost/xe")

    def insertarDepartamento(self, id, nombre, localidad):
        sql = "insert into DEPT values (:id, :nom, :loc)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, nombre, localidad,))#la ',' ultima interesa porque es algo digamos estndar para todos los motores bd
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def eliminarDepartamento(self, id):
        sql = "delete from DEPT where dept_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def modificarDepartamento(self, id, nombre, localidad):
        sql = "update DEPT set dnombre = :nom, loc = :loc where dept_no = :id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (nombre, localidad, id,))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

