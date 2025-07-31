from add import add , sub , mul
from mymodule import checkNUMBER , person

result1 = add(4 , 5)
print(f'The result of addition is: {result1}')

result2 = sub(4 , 5)
print(f'The result of subtraction is: {result2}')

result3 = mul(4 , 5)
print(f'The result of multiplication is: {result3}')

try:
    checkNUMBER(150)
except Exception as e:
    print(e)
    
p1 = person()
p1.name("vishnusai")