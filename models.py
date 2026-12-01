class Person:
    def __init__(self, person_id, name, phone):
        self.person_id = person_id
        self.name = name
        self.phone = phone
    def __str__(self):
        return f"{self.name} (ID:{self.person_id})"
    def to_dict(self):
        return {"typ": self.__class__.__name__, "person_id": self.person_id, "name": self.name, "phone": self.phone}
class Doctor:
    def __init__(self,person_id, name, phone,start_hour,end_hour):
        super().__init__(person_id, name, phone)
        self.start_hour = start_hour
        self.end_hour = end_hour
        @property
    def start_hour (self):
        return self.start_hour
    
        @start_hour.setter
