import mysql.connector 

mylb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password=""
)

mycursor = mylb.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS Aarya")
