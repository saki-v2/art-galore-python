class Person:
    def __init__(self, name, email):
        self.name = name 
        self.email = email
        
    def validate_name(self):
        name = name.strip()

        if not name:
            raise ValueError("Name is required")
        elif len(name) < 2 :
            raise ValueError("Name is too short")
        elif len(name) > 30 :
            raise ValueError("Name is too long")
        elif not name.replace(" ", "").isalpha():
            raise ValueError("Letters only")
        return name

    def validate_email(self):
        pass