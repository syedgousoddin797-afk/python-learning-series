from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self,n):
        self.no_of_typer = n
        print(f'the no of typers : {self.no_of_typer}')

    @abstractmethod
    def start(self):
         pass

    def display(self):
        print("Hi i am displaying the Vehicle class")