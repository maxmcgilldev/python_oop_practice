class Person():
    species = "mammal"

    def __init__(self,name,age):
        self.name = name
        self.age = age

human1 = Person("jodie",22)
print(human1.age)