import fnmatch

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

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, email):
        email = email.strip()

        if not email:
            raise ValueError("Email cannot be empty")
        elif " " in email:
            raise ValueError("Email cannot contain spaces")
        elif not fnmatch.fnmatch(email, "?*@gmail.com"):
            raise ValueError("Invalid Email")
           
        self.__email = email
            





try:
    p = Person(1, "alvan", "a@x.com")
    print(f"{p.name}")
except ValueError as e:
    print(f"error: {e}" )
