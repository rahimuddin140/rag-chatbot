from pathlib import Path

import pandas as pd

path = Path(__file__).parent / "SAMPLE.PDF" / "Online_Food_Delivery_Industry_Study.xlsx"

# Load every worksheet and keep each sheet in a dictionary.
sheets = pd.read_excel(path, sheet_name=None)

print("Sheet names:")
for sheet_name in sheets:
    print(sheet_name)