from typing import Dict, List, Tuple, Optional
from tempfile import SpooledTemporaryFile
from models.management_base import ManagementBase


def load_and_save_data_from_scv_and_return_data(temp_file: SpooledTemporaryFile, management_base: ManagementBase) -> Dict[str, str]:
    from models.class_base import BaseCSV
    base_csv = BaseCSV(temp_file)
    base_csv.load_soldiers_into_the_base()
    # ניקוי המיטות הקודמות לפני הקצאה חדשה
    for building in management_base.buildings.values():
        for room in building:
            for bed_index in range(len(room)):
                if room[bed_index] is not None:
                    room[bed_index].placement_status = "waiting"
                    room[bed_index] = None
    # עדכון ה-instance הקיים עם החיילים החדשים
    management_base.soldiers = base_csv.soldiers
    management_base.assigning_soldiers_into_beds()
    return summary_of_the_data(management_base)

def summary_of_the_data(management_base: ManagementBase) -> Dict[str, str]:
    count_assigned: int = len(management_base.max_soldier_distance_from_the_base())
    count_waiting: int = len(management_base.soldiers_waiting_to_be_deployed())
    list_of_all_soldiers_with_info: List[Dict[str, str]] = get_soldiers_waiting_to_be_deployed(management_base) + get_assigning_soldiers_into_beds(management_base)
    return {"the number of soldiers assigned": f"{count_assigned}",
            "the number of soldiers waiting": f"{count_waiting}",
            "the details of all soldiers": f"{list_of_all_soldiers_with_info}"}

def get_soldiers_waiting_to_be_deployed(management_base: ManagementBase) -> List[Dict[str, str]]:
    result: List[Dict[str, str]] = []
    soldier_list = management_base.soldiers_waiting_to_be_deployed()
    for soldier in soldier_list:
        result.append({"id_number": f"{soldier.id_number}", "not assigned": "He is on the waiting list."})
    return result

def get_location_of_soldier_bed(management_base: ManagementBase, id_number: str) -> Optional[Tuple[str, int, int]]:
    result: Optional[Tuple[str, int, int]] = None
    for name, building in management_base.buildings.items():
        for room_index, room in enumerate(building):
            for bed in range(len(room)):
                if room[bed] is not None and room[bed].id_number == id_number:
                    result = (name, room_index, bed)
    return result

def get_assigning_soldiers_into_beds(management_base: ManagementBase) -> List[Dict[str, str]]:
    result: List[Dict[str, str]] = []
    soldier_list = management_base.max_soldier_distance_from_the_base()
    for soldier in soldier_list:
        res = get_location_of_soldier_bed(management_base, soldier.id_number)
        if res:
            result.append({"id_number": f"{soldier.id_number}", "assigned": f"He is on the building {res[0]} at room {res[1]} at bed {res[2]}."})
    return result



