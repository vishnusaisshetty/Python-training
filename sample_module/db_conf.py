import mysql.connector

def getDb():
    mydb = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "roottoor",
        database = "vishnusai_cse"
    )
    print("Connection established:",mydb)
    return mydb
