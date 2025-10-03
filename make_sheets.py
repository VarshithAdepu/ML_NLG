import os
import re
import pandas as pd
from datetime import datetime

def create_annotated_excel_by_language(root_dir: str, input_discourse_dir: str, output_file: str) -> None:
    """
    Reads .txt files, extracts info (proper filename, date, lang, model),
    and stores it in Excel sheets grouped by language. Leaves 3 blank rows
    between each entry.
    """
    
    # Updated regex to handle any number of words/underscores
    file_pattern = re.compile(
        r'(?P<day>\d{1,2})_(?P<month>\w{3})_(?P<year>\d{2})_(?P<filename>.*?)_(?P<lang>bangla|english|hindi|tamil|telugu)_(?P<model>gemini|gemma|llama|[\w\.\-]+)'
    )

    # Regex for input discourse filenames
    input_pattern = re.compile(r'(?P<day>\d{1,2})_(?P<month>\w{3})_(?P<year>\d{2})_')

    # Load all input discourses into a dictionary keyed by date
    input_discourses = {}
    for file in os.listdir(input_discourse_dir):
        if not file.endswith(".txt"):
            continue
        match = input_pattern.match(file)
        if not match:
            continue
        date_key = f"{match.group('day')}-{match.group('month')}-{match.group('year')}"
        with open(os.path.join(input_discourse_dir, file), 'r', encoding='utf-8') as f:
            input_discourses[date_key] = f.read().strip()

    # Container: language -> row_key -> data
    data_by_language = {}

    for root_path, dirs, files in os.walk(root_dir):
        folder_type = os.path.basename(root_path).lower()
        if folder_type not in ["json", "linearized", "usr"]:
            continue

        for file in files:
            if not file.endswith(".txt"):
                continue

            filename_without_ext = os.path.splitext(file)[0]
            match = file_pattern.match(filename_without_ext)
            if not match:
                continue

            day = match.group('day')
            month = match.group('month')
            year = match.group('year')
            proper_filename = match.group('filename').replace('_', ' ').title().strip()
            lang = match.group('lang')
            model = match.group('model')
            date_of_generation = f"{day}-{month}-{year}"

            file_path = os.path.join(root_path, file)
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read().strip()

            if lang not in data_by_language:
                data_by_language[lang] = {}

            row_key = f"{date_of_generation}_{model}_{proper_filename}"
            if row_key not in data_by_language[lang]:
                data_by_language[lang][row_key] = {
                    "File Name": proper_filename,
                    "Date of generation": date_of_generation,
                    "Model name": model,
                    "Language": lang.capitalize(),
                    "Input Discourse": input_discourses.get(date_of_generation, ""),
                    "Output Sys 1": "",
                    "Score sys 1-USR": "",
                    "Output sys 2": "",
                    "Score sys 2-LIN": "",
                    "Output sys 3": "",
                    "Score sys 3-JSON": ""
                }

            if folder_type == "usr":
                data_by_language[lang][row_key]["Output Sys 1"] = content
            elif folder_type == "linearized":
                data_by_language[lang][row_key]["Output sys 2"] = content
            elif folder_type == "json":
                data_by_language[lang][row_key]["Output sys 3"] = content

    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        for lang, rows_dict in data_by_language.items():
            df = pd.DataFrame(list(rows_dict.values()))
            
            df['Date of generation (datetime)'] = pd.to_datetime(df['Date of generation'], format='%d-%b-%y')
            df = df.sort_values(by='Date of generation (datetime)')
            df = df.drop(columns=['Date of generation (datetime)'])
            
            # Create a new DataFrame with blank rows
            df_with_blanks = pd.DataFrame()
            header_row = df.columns.to_frame().T
            df_with_blanks = pd.concat([df_with_blanks, header_row])

            for index, row in df.iterrows():
                row_df = pd.DataFrame([row.tolist()], columns=df.columns)
                df_with_blanks = pd.concat([df_with_blanks, row_df], ignore_index=True)
                # Add 3 blank rows
                df_with_blanks = pd.concat([df_with_blanks, pd.DataFrame([[''] * len(df.columns)] * 3, columns=df.columns)], ignore_index=True)
            
            # The first row is the header, which is already there. So, we drop it before writing.
            df_with_blanks = df_with_blanks.iloc[1:]
            
            sheet_name = re.sub(r'[^\w\s-]', '', lang)[:30]
            df_with_blanks.to_excel(writer, sheet_name=sheet_name, index=False, header=True)

    print(f"Excel created: {output_file}")
create_annotated_excel_by_language(
    root_dir="Outputs",
    input_discourse_dir="Input_discourse",
    output_file="annotated_data.xlsx"
)


