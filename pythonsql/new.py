import mysql.connector 

mylb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password="",
    database = "aarya"
)

mycursor = mylb.cursor()

mycursor.execute("CREATE TABLE costumer (name VARCHAR(255), address VARCHAR(255))")
