from typing import List, Dict, Optional
from models.buildings import Building
from models.soldier import Soldier


class ManagementBase:
    def __init__(self, buildings: Building, soldiers: List[Soldier]) -> None:
        self.buildings: Dict[str, List[List[Optional[Soldier]]]] = buildings.buildings
        self.soldiers: List[Soldier] = soldiers

        self.assigning_soldiers_into_beds()

    def number_of_available_beds(self) -> int:
        counter_of_beds: int = 0
        for building in self.buildings.values():
            for room in building:
                for bed in room:
                    if not bed:
                        counter_of_beds += 1
        return counter_of_beds

    def max_soldier_distance_from_the_base(self) -> List[Soldier]:
        num: int = self.number_of_available_beds()
        were_assigned: List[Soldier] = []
        all_distance_from_the_base: List[int] = []
        for soldier in self.soldiers:
            num = int(soldier.distance_from_the_base)
            all_distance_from_the_base.append(num)

        while num != 0 and all_distance_from_the_base:
            max_distance_from_the_base: int = max(all_distance_from_the_base)
            for soldier in self.soldiers:
                num = int(soldier.distance_from_the_base)
                if num == max_distance_from_the_base:
                    if soldier.placement_status == "waiting":
                        were_assigned.append(soldier)
                        num -= 1
            num_index: int = all_distance_from_the_base.index(max_distance_from_the_base)
            all_distance_from_the_base.pop(num_index)
        return were_assigned

    def assigning_soldiers_into_beds(self) -> None:
        soldiers_for_deployment: List[Soldier] = self.max_soldier_distance_from_the_base()
        for building in self.buildings.values():
            for room in building:
                for bed in range(len(room)):
                    if not soldiers_for_deployment:
                        break
                    else:
                        soldier: Soldier = soldiers_for_deployment.pop()
                        soldier.placement_status = "inserted"
                        room[bed] = soldier

    def soldiers_waiting_to_be_deployed(self) -> List[Soldier]:
        soldiers_waiting: List[Soldier] = []
        for soldier in self.soldiers:
            if soldier.placement_status == "waiting":
                soldiers_waiting.append(soldier)
        return soldiers_waiting

