import csv
from io import StringIO
from typing import List, Any
from tempfile import SpooledTemporaryFile

from Validations.checking_soldier import checking_if_id_soldier_its_correct
from models.soldier import Soldier


class BaseCSV:
    def __init__(self, file: SpooledTemporaryFile) -> None:
        self.file: SpooledTemporaryFile = file
        self.soldiers: List[Soldier] = []

    def load_soldiers_into_the_base(self) -> None:
        decoded: str = self.file.read().decode('utf-8')
        reader: csv.DictReader = csv.DictReader(StringIO(decoded))
        for row in reader:
            soldier: Soldier = Soldier(row["מספר אישי"], row["שם פרטי"], row["שם משפחה"], row["מין"], row["עיר מגורים"], row["מרחק מהבסיס"])
            if checking_if_id_soldier_its_correct(soldier.id_number):
                self.soldiers.append(soldier)





