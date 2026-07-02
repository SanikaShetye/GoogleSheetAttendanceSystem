from modules.google_sheet import connect_sheet

sheet = connect_sheet()

print(sheet.title)

print(sheet.get_all_records()[:5])