from classes.person import Person

class Artist(Person):
    def __init__(self, id, name, email, bio, location, specialty):
        super().__init__(id, name, email)
        self.bio = bio
        self.location = location
        self.specialty = specialty

    