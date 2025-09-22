import os
import re
from pathlib import Path

def process_text(text):
    """
    Splits text into sentences based on common delimiters
    and keeps the punctuation at the end of each sentence.
    """
    # Normalize spaces
    text = re.sub(r'\s+', ' ', text.strip())

    # Split into sentences but keep delimiters (lookahead)
    sentences = re.split(r'(?<=[।.!?])\s+', text)

    # Clean and keep punctuation
    return [s.strip() for s in sentences if s.strip()]

def process_folders(input_parent, output_parent):
    """
    Reads all files from input_parent folder, processes them, and writes
    results to output_parent with the same structure.
    """
    input_parent = Path(input_parent)
    output_parent = Path(output_parent)

    for root, _, files in os.walk(input_parent):
        for file in files:
            if file.endswith(".txt"):
                input_file_path = Path(root) / file
                relative_path = input_file_path.relative_to(input_parent)
                output_file_path = output_parent / relative_path

                # Create output folder path if needed
                output_file_path.parent.mkdir(parents=True, exist_ok=True)

                # Read file content
                with open(input_file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Process text
                processed_sentences = process_text(content)

                # Write processed content to output file
                with open(output_file_path, "w", encoding="utf-8") as f:
                    f.write("\n".join(processed_sentences))

    print(f"Processing completed. Output saved in: {output_parent}")

# Example usage
input_parent_folder = "DATA"    # main folder containing subfolders
output_parent_folder = "DATA_OUT"  # output folder
process_folders(input_parent_folder, output_parent_folder)
