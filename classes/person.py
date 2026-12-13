class Person:
    def __init__(self, id, name, email):
        self._id = id 
        self.name = name 
        self.email = email

    @property
    def name(self):
        return self.__name


    @name.setter
    def name(self, name):
        name = name.strip()

        if not name:
            raise ValueError("Name is required")
        elif len(name) < 2 :
            raise ValueError("Name is too short")
        elif len(name) > 30 :
            raise ValueError("Name is too long")
        elif not name.replace(" ", "").isalpha():
            raise ValueError("Letters only")
        
        self.__name = name










try:
    p = Person(1, "a", "a@x.com")
    print(f"{p.name}")
except ValueError as e:
    print(f"error: {e}" )
