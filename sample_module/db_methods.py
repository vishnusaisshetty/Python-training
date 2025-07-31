from db_conf import getDb

def insertData(id , name , email , mobile, password):
    mydb = getDb()
    mycursor = mydb.cursor()
    
    val = (id , name , email , mobile, password)
    insert = "INSERT INTO user (id, name, email, mobile, password) VALUES (%s, %s, %s, %s, %s)"
    mycursor.execute(insert , val )
        
    print("\n\t\t--- You have been inserted successfully ---\n")

    mydb.commit()
    mydb.close()


def updateData(name , id):
    mydb = getDb()
    mycursor = mydb.cursor()
    
    mycursor.execute("UPDATE user set name=%s  where id=%s" , (name , id))

    mydb.commit()
    mydb.close()

    
def deleteData(id):
    mydb = getDb()
    mycursor = mydb.cursor()
    mycursor.execute("DELETE FROM user WHERE id = %s",(id,))
    print("deleted sucessfully")

    mydb.commit()
    mydb.close()

    
def selectionData():
    
    mydb = getDb()
    mycursor = mydb.cursor()
    sql = "SELECT * from user"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    
    mydb.close()
    return result
