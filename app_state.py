from typing import List
from models.buildings import Building
from models.management_base import ManagementBase
from models.soldier import Soldier

# יצירת instance גלובלי של ManagementBase שישמר לכל אורך חיי האפליקציה
buildings: Building = Building()
management_base_instance: ManagementBase = ManagementBase(buildings, [])

