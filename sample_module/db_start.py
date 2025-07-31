from db_methods import insertData , updateData , deleteData , selectionData

# insertData("16" , "dell" ,"dell@gmail.com","2365" , "ajhwnrh" )
# updateData("hp" , 16)
# deleteData(2)
result = selectionData()
for data in result:
    print(data)
    