import mysql.connector
conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "roottoor",
    database = "vishnusai_cse"
)

print(conn)

mycursor = conn.cursor()
mycursor.execute("SELECT * FROM user")
myresult = mycursor.fetchall()
for x in myresult:
    print(x)