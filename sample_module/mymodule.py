def checkNUMBER(num):
    if(num < 100):
        raise Exception("The number should be greater than or equal to 100")
    else:
        raise ValueError(f'You have entered the number is:{num}')
    
    

class person:
    def name(self , name):
        print(name)