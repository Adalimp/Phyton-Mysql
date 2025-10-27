import mysql.connector 
import re

conexion=mysql.connector.connect(user="root", password="JuanPuebl0",
                host="127.0.0.1",
                database= "users",
                port ="3307",)
miCursor = conexion.cursor()
usuario = input("Insertar usuario: ")
password = input("Insertar contrasena: ")
sql_injection_regex = re.compile(r"['\";:\-\(\)\{\}\[\]\<\>\*\=\+'%`]")

usuario_limpio = sql_injection_regex.sub("",usuario)
miCursor = conexion.cursor()

sql = "SELECT * FROM acceso WHERE usuario = %s AND contrasena = '{}'".format(password)
username = (usuario,)

miCursor.execute(sql, username)



myresult = miCursor.fetchall()
for x in myresult:
    print(x)
                                 
                                 
                                 