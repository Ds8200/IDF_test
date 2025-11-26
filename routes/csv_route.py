from tempfile import SpooledTemporaryFile
from typing import Dict
from fastapi import APIRouter, UploadFile, File
from csv_handler import load_and_save_data_from_scv_and_return_data
import app_state

router = APIRouter(prefix="/csv", tags=["csv"])

@router.post("/assignWithCsv")
def upload_csv(file: UploadFile = File(...)) -> Dict[str, str]:
    temp_file = SpooledTemporaryFile()
    temp_file.write(file.file.read())
    temp_file.seek(0)
    return load_and_save_data_from_scv_and_return_data(temp_file, app_state.management_base_instance)







