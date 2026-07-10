class Person:
    def __init__(self, name, id_number):

        self.name = name
        self.id_number = id_number

    def display(self):

        print("Name:", self.name, "ID Number:", self.id_number)

class Employee(Person):

    def __init__(self, name, id_number, salary, position):

        self.salary = salary
        self.position = position
        Person.__init__(self, name, id_number)

a = Employee("Rahul", 886012, 20000, "Intern")
a.display()

    

