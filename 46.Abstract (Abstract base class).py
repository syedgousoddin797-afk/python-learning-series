#ABSTRACTION
'''
the process of hiding or exposing only the necessary functionalities and
and interfaces to interact with an object or a system

->why use Abstraction?
1.simplicity and clarity
2.modularity and Reusability
3.Encapsulation of complecity
4.Flexibility and Extensibility

->when use abstraction?
1.Dealing with complex systems where here many interrelated components
2.Designing libraries that will be used by others, as it helps in creating clear APIs.
3.Promoting code maintainability and scalability, especially in large projects
    where clarity and modularity are crucial


->Abstract Base class
This is our class which takes ABC.
we create abstract methods which are like "reminders" to any class that inherits us.

->Fulfill Abstraction

Because we inherit vehicle,which is an ABC.
we must complete the info aby abstractmethods.

CODE:

from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, make, model, year):
        self.make = make
        self.model = modle
        self.year = year
    @abstractmethod
    def display_info(self):
        pass

class Car(Vehicle):
    def __init__(self, make, model, year, num_doors):
        super.__init__(make,model,year)
        self.num_doors = num_doors

    def display_info(self):
        print(f"car: {self.year},{self.model},{self.num_doors} doors")
        
#using Abstraction

car - Car("Porsche", "cayenne S", 2022, 4)
car.display_info()


'''





















