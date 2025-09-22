import os
from pathlib import Path
import pandas as pd

LANGUAGES = {"telugu", "tamil", "hindi", "sanskrit", "bangla", "english"}  # allowed languages

def detect_language(base_name: str) -> str:
    """
    Returns the first language from LANGUAGES found inside the base_name.
    If no match, returns the whole base_name.
    """
    lower_name = base_name.lower()
    for lang in LANGUAGES:
        if lang in lower_name:
            return lang  # return the matched language
    return base_name  # fallback: return whole name if nothing matches

def create_text_sheet(input_parent, output_excel):
    """
    Reads all text files from subfolders, places content in columns,
    and saves to a single Excel sheet.
    Column names = foldername + '-' + text_between_last_underscore_and_txt
    """
    input_parent = Path(input_parent)
    file_data = {}

    for root, _, files in os.walk(input_parent):
        for file in files:
            if file.endswith(".txt"):
                file_path = Path(root) / file
                folder_name = Path(root).name

                # Extract text between last underscore and .txt
                base_name = Path(file).stem

                # detect language from filename
                language = detect_language(base_name)

                # create header name
                column_name = f"{folder_name}-{language}"

                # Read lines
                with open(file_path, "r", encoding="utf-8") as f:
                    lines = [line.strip() for line in f.readlines()]

                file_data[column_name] = lines

    # Normalize all columns to have equal rows
    max_length = max(len(lines) for lines in file_data.values())
    for key, lines in file_data.items():
        file_data[key] += [""] * (max_length - len(lines))

    # Create DataFrame and export to Excel
    df = pd.DataFrame(file_data)
    df.to_excel(output_excel, index=False)
    print(f"Excel file created: {output_excel}")

# Example usage
input_folder = "DATA_OUT"        # Folder containing subfolders and files
output_excel_file = "NLG_DATA.xlsx"
os.makedirs(Path(output_excel_file).parent, exist_ok=True)

create_text_sheet(input_folder, output_excel_file)
