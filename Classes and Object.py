# Create a Class
class user:
    def __init__(self,name,age,email):
        self.name=name
        self.age=age
        self.email=email

    def greeting(self):
        return f'My name is {self.name} and my age is {self.age} year old'
    def birthday(self):
        self.age+=1
    
hassnain=user('Hassnain Ali',21,'abc@gmail.com')
hassnain.birthday()
print(hassnain.greeting())