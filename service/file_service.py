import pandas as ps
import os
from streamlit.typing import UploadedFile
from enums.general_enums import FileEnum

def get_file(path):
    with open(path, "rb") as file:
        return file.read()

def get_next_file_backup_number(path):
    list_dir = os.listdir(path)
    return len(list_dir) + 1

def process_file_data_quilombolas(new_csv_file: UploadedFile):
    if new_csv_file.type not in FileEnum.PERMITTED_EXTENSION:
        raise ValueError("Extensão não permitida.")

    new_csv_file = ps.read_csv(new_csv_file)
    headers = new_csv_file.columns.tolist()

    # Verify headers of the file
    if headers != FileEnum.PERMITTED_HEADERS:
        raise ValueError("Colunas do arquivo inválidas.")

    old_file_path = "data/comunidades_quilombolas_goias.csv"
    old_file = get_file(old_file_path)
    if not old_file:
        raise ValueError("Não foi possível obter o arquivo antigo.")

    backup_path = "data/backup"
    os.makedirs(backup_path, exist_ok=True)

    name, extension = os.path.splitext(os.path.basename(old_file_path))

    backup_number = get_next_file_backup_number(backup_path)
    backup_name = f"{name}_backup_{backup_number}{extension}"

    # Save file backup
    with open(os.path.join(backup_path, backup_name), "wb") as backup:
        backup.write(old_file)

    # Save new file
    new_csv_file.to_csv(old_file_path, index=False)
    return True