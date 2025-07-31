import mysql.connector
input_sql = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "roottoor",
    database = "vishnusai_cse"
)

print("Connection established:",input_sql)

mycursor = input_sql.cursor()

# count = int(input("Enter the number of users to insert:"))
# for i in range(count):
    
#     id = input("Enter the id:")
#     name = input("Enter the name:")
#     email = input("Enter the email:")
#     mobile = input("Enter the phno:")
#     password = input("Enter the password:")
#     mycursor.execute("INSERT INTO user (id , name , email , mobile , password) VALUES(%s , %s , %s , %s , %s)" , (id , name , email , mobile , password))
    
# print("\n\t\t--- You have been inserted successfully ---\n")

# input_sql.commit()

    # code to fetch if the email is existed or not ...
# intput = input("Enter the email to find the details:")
# mycursor.execute("SELECT * FROM user where email = %s" , (intput,))

# myresult = mycursor.fetchall()
# print(myresult)

# if myresult [0][0] >=1:
#     print("Email already exist")
# else:
#     print("Email does not exist")

# # for x in myresult:
# #     print(x)

# input_sql.close()





#         #code for the query is available print its existed else take the input from thr user
# intput = input("Enter the email to find the details:")
# mycursor.execute("SELECT * FROM user where email = %s" , (intput,))

# myresult = mycursor.fetchall()
# print(myresult)

# if myresult:
#     print("Email already exist")
# else:
#     print("Email does not exist. Please enter new user details:")
#     id = input("Enter the id:")
#     name = input("Enter the name:")
#     email = input("Enter the email:")
#     mobile = input("Enter the phno:")
#     password = input("Enter the password:")
#     mycursor.execute("INSERT INTO user (id , name , email , mobile , password) VALUES(%s , %s , %s , %s , %s)" , (id , name , email , mobile , password))

#     input_sql.commit()
#     print("\n\t\t--- You have been inserted successfully ---\n")

# input_sql.close()


        #code for the update by taking the details from the use and chamging it
mycursor = input_sql.cursor()
mycursor.execute("SELECT * FROM user")
myresult = mycursor.fetchall()
for x in myresult:
    print(x)
    
name = input("Enter the name to change:")
id = input("Enter the id number to change the details:")
mycursor.execute("UPDATE user set name=%s  where id=%s" , (name , id))

input_sql.commit()

print("\n\t\t--- You have been updated successfully ---\n")
mycursor.execute("SELECT * FROM user")
myresult = mycursor.fetchall()
for x in myresult:
    print(x)

input_sql.close()

