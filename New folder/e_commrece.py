import sqlite3

conn = sqlite3.connect("e_commerce.db")
cursor = conn.cursor()
cursor.execute(''' 
               CREATE TABLE IF NOT EXISTS customer (
                   u_id INTEGER PRIMARY KEY AUTOINCREMENT ,
                   name TEXT NOT NULL , emali TEXT NOT NULL ,
                   password TEXT NOT NULL
                   )
                   ''')

cursor.execute(''' 
               CREATE TABLE IF NOT EXISTS order (
                   o_id INTEGER PRIMARY KEY AUTOINCREMENT ,
                   c_id INTEGER, FORIGN KEY(c_id) REFRENCES customer (u_id) ,
                   ammount NUMBER ,
                   date DATE
                   )
                   ''')

cursor.execute(''' 
               CREATE TABLE IF NOT EXISTS product (
                   p_id INTEGER PRIMARY KEY AUTOINCREMENT ,
                   name TEXT NOT NULL ,
                   price NUMBER ,
                   discription TEXT
                   )
                   ''')

cursor.execute('''
               CREATE TABLE IF NOT EXISTS payment (
                   pay_id INTEGER PRIMARY KEY AUTOINCREMENT ,
                   type TEXT NOT NULL ,
                   ammount NUMBER
                   )
                   ''')

cursor.execute(''' 
               CREATE TABLE IF NOT EXISTS category (
                   cat_id INTEGER PRIMARY KEY AUTOINCREMENT ,
                   name TEXT NOT NULL ,
                   picture TEXT ,
                   discription TEXT
                   )
                   ''')

cursor.execute(''' 
               CREATE TABLE IF NOT EXISTS cart (cart_id INTEGER PRIMARY KEY AUTOINCREMENT ,
               u_id INTEGER , FORIGN KEY(u_id) REFRENCES customer (u_id) 
               )
               ''')



conn.commit()
conn.close()
