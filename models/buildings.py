from typing import Dict, List, Optional
from models.soldier import Soldier


class Building:

    def __init__(self, rooms: int = 10, beds_in_every_room: int = 8) -> None:
        self.rooms: int = rooms
        self.beds_in_every_room: int = beds_in_every_room
        self.buildings: Dict[str, List[List[Optional[Soldier]]]] = {}

        self.add_building("Dorm A")
        self.add_building("Dorm B")

    def add_building(self, name_of_building: str) -> None:
        building: List[List[Optional[Soldier]]] = []
        for i in range(self.rooms):
            room: List[Optional[Soldier]] = []
            for j in range(self.beds_in_every_room):
                room.append(None)
            building.append(room)
        self.buildings[name_of_building] = building

