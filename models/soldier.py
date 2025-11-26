
class Soldier:
    def __init__(self, id_number: str, first_name: str, last_name: str, gender: str,
                 city_of_residence: str, distance_from_the_base: str) -> None:
        self.id_number: str = id_number
        self.first_name: str = first_name
        self.last_name: str = last_name
        self.gender: str = gender
        self.city_of_residence: str = city_of_residence
        self.distance_from_the_base: str = distance_from_the_base
        self.placement_status: str = "waiting"



