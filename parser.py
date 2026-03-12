import pandas as pd
import re
from database import save_parcel


def detect_status(filename):

    name = filename.lower()

    if "отправ" in name:
        return "Отправлено"

    if "поступ" in name:
        return "Поступило"

    return "Неизвестно"

def is_personal_code(value):
    return bool(re.match(r"[A-Z]+-\d+", value))

def is_track_code(value):
    return len(value) > 10


def is_date(value):
    return "." in value or "-" in value


"""
def parse_excel(file_path, filename):

    status = detect_status(filename)

    df = pd.read_excel(file_path, header=None)

    df = df.iloc[:, :3]

    df.columns = ["date","track","code"]

    count = 0

    for _,row in df.iterrows():

        track = str(row["track"]).strip()
        code = str(row["code"]).strip()
        date = str(row["date"])

        if track == "nan":
            continue

        save_parcel(track,code,status,date)

        count += 1

    return count
"""

def parse_excel(file_path, filename):

    status = detect_status(filename)

    df = pd.read_excel(file_path, header=None)

    count = 0

    for _, row in df.iterrows():

        track = None
        code = None
        date = None

        for cell in row:

            value = str(cell).strip()

            if value == "nan":
                continue

            if not code and is_personal_code(value):
                code = value

            elif not track and is_track_code(value):
                track = value

            elif not date and is_date(value):
                date = value

        if track and code:
            save_parcel(track, code, status, date)
            count += 1

    return count