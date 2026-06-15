# it is a dictionary that is used to tell whether the key for which the value existed is of what data type 
from typing import TypedDict

class Person(TypedDict):

    name : str 
    age : int

new_person : Person = {'name' : 'sidharth' , 'age': 18}
new_person1 : Person = {'name' : 'sidharth' , 'age': '18'}

print(new_person) 
print(new_person1)
