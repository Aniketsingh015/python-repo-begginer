#there can be an instance attributes or there can be an class attributes

class Employee:#this is the classes
    company="Asus"#this is a class attribute

#this is a constructor
    def __init__(self,salary,name,bond,company):
        self.salary=salary
        self.name=name
        self.bond=bond
        self.company=company

#this is the functions of the classe
    def get_salary(self):
        return self.salary

e1=Employee(3400,"John",3,"Tesla")
#here we have also added a company so this become a instance attribute now whenever we have a instanc attribute and we call it,will get printed but if not it will take class attirbutes

print(e1.company)

#object introspection is used to get me all the methods present for that object

print(dir(e1))

#now if u want to print the class attribute then just call the class with the thing u want

# print(Employee.company)#this will always print class attribute``