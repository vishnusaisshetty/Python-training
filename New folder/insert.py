
import sqlite3

conn = sqlite3.connect("mydata.db")
cursor = conn.cursor()

count = int(input("Enter the number of users to insert:"))
for i in range(count):
    
    name = input("Enter the name:")
    age = input("Enter the age:")
    cursor.execute("INSERT INTO users (name , age) VALUES(? , ?)" , (name,age))
    print(cursor.rowcount, 'rows affected')
# cursor.execute("INSERT INTO users (name , age) VALUES(? , ?)" , ("Bob" , 28))



# import sqlite3

# conn = sqlite3.connect("mydata.db")
# cursor = conn.cursor()
# # cursor.execute("UPDATE users set name = 'Ali' where id = 1")
# # cursor.execute("DELETE FROM users where id = 4")

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)
conn.commit()  
conn.close()  

