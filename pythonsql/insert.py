import mysql.connector

mylb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passward = "",
    databaase = "aarya"
)

mycursor = mylb.cursor

sql = "INSERT INTO costumer (name,address) VALUES(%s,%s)"
val = ("Aarya","kolhapur")

mycursor.execute(sql,val)

mylb.commit()

print(mycursor.rowcount, "1 record insert")