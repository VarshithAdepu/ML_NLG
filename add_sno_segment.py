from openpyxl import Workbook

def extract_sentences_to_excel(input_path, output_path):
    """
    Extracts lines starting with '#' from an input file and
    writes them to an Excel (.xlsx) file with serial numbers.
    """
    sentences = []

    # Read sentences
    with open(input_path, "r", encoding="utf-8") as infile:
        for line in infile:
            line = line.strip()
            if line.startswith("#"):
                sentence_text = line[1:].strip()  # remove leading #
                sentences.append(sentence_text)

    # Create Excel workbook
    wb = Workbook()
    ws = wb.active
    ws.title = "Original_Segments"

    # Header row
    ws.append(["S.No", "Original Segments"])

    # Add data rows
    for idx, sentence in enumerate(sentences, 1):
        ws.append([idx, sentence])

    # Save Excel file
    wb.save(output_path)
    print(f"✅ Extracted {len(sentences)} sentences to {output_path}")

# Example usage:
extract_sentences_to_excel("./Gold_data/24_sep_25_Q_n_A.txt", "Original_Segments.xlsx")
