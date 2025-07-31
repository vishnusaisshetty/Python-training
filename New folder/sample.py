# import sqlite3

# conn = sqlite3.connect("mydata.db")
# cursor = conn.cursor()
# cursor.execute(''' CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT , name TEXT NOT NULL , age INTEGER) ''')
# conn.commit()
# conn.close()

# num = input("Enter the number:")

# try:
#     if not num.isnumeric():
#         raise ValueError("Input is not valid")
#     else:
#         print(num)
    
# except ValueError as e:
#     print(e)


# def calculator():
#     print("simple calculator")
#     while True:
#         num = input("Enter the number:")
#         try:
#             # if not num.isnumeric():
#             #     print("bye")
#             #     break
#             result = eval(num)
#             print(f'Result : {result}')
        
#         except Exception as e:
#             print(e)
            
# calculator()                


# def calculator():
#     print("simple calculator")
#     while True:
#         try:
#             num1 = int(input("Enter the num1 = "))
#             op = input("Enter the operator = ")
#             num2 = int(input("Enter the num2 = "))
            
#             if op == '+':
#                 res = num1 + num2
#                 print(res)
#                 break
            
#             elif  op == '-':
#                 res = num1 - num2
#                 print(res)
#                 break
            
#             elif  op == '/':
#                 res = num1 / num2
#                 print(res)
#                 break
              
#             elif op == '*':
#                 res = num1 * num2
#                 print(res)
#                 break
        
#         except Exception as e:
#             print(e)


# calculator() 
        

