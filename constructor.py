class Employee:#this is the classes

#this is a constructor
    def __init__(self,salary,name,bond):
        self.salary=salary
        self.name=name
        self.bond=bond

#this is the functions of the classe
    def get_salary(self):
        return self.salary

    def get_info(self):
        print(f"the name of the employee is{self.name}.His salary is {self.salary}.THe bond is for{self.bond}")


#here we are implementing new object 
e1=Employee(34000,"John Doe",4)
e1.get_info()
