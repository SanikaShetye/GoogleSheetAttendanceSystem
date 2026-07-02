import gspread
import pandas as pd
from google.oauth2.service_account import Credentials
from config.settings import SHEET_ID, SHEET_NAME

def connect_sheet():

    scope = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        "service_account.json",
        scopes=scope
    )

    client = gspread.authorize(creds)

    spreadsheet = client.open_by_key(SHEET_ID)

    sheet = spreadsheet.worksheet(SHEET_NAME)

    return sheet


def load_data(sheet):
    data = sheet.get_all_records()
    return pd.DataFrame(data)