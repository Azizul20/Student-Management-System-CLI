class Person:
    def __init__(self, name:str, age:int, address:str):
        self.name = name
        self.age = age
        self.address = address
        
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("❌Name cannot be empty.")
        self._name = value.strip()
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("❌Age must be an positive integer")
        self._age = value
    
    @property
    def address(self):
        return self._address
    
    @address.setter
    def address(self, value):
        if not value.strip():
            raise ValueError("❌Address cannot be empty.")
        self._address = value.strip()
        
    def __str__(self):
        return f"Name:    {self.name}\nAge:     {self.age}\nAddress: {self.address}"
        
    def display_person_info(self):
        print("Person Information:")
        print("==================================")
        print(self.__str__(),end="\n\n")
    
# example for testing
"""if __name__ == "__main__":
    person = Person("John Doe", 30, "123 Main St")
    person1 = Person("Jane Smith", 25, "456 Elm St")
    person2 = Person("Alice Johnson", 28, "789 Oak St")
    person3 = Person("Bob Brown", 22, "101 Pine St")
    person.display_person_info()
    person1.display_person_info()
    person2.display_person_info()
    person3.display_person_info()"""
    