class Animal:
    location="Australia"

    #constructor
    def __init__(self,name):
        self.name=name
    
    #function
    def speak(self):
        print("Generic animal sound")

#inherited
class Dog(Animal):
    def speak(self):
        super().speak()#this will totaly inherit the parent  class function
        print("Woof!")
        
# a=Animal("dog")
# a.speak()

# øbject created
d=Dog("Bruno")
d.speak()
