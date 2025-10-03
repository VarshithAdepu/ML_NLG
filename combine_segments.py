import os

def extract_input_discourse(source_dir: str, output_dir: str, join_with: str = " ") -> None:
    """
    Reads all .txt files from `source_dir`, extracts the second-line content
    (lines starting with '#') from each <segment_id> block, combines them into
    a single paragraph, and saves it as a new file with the same filename
    inside `output_dir`.

    :param source_dir: Folder containing the source .txt files.
    :param output_dir: Folder where the processed files should be written.
    :param join_with:  Separator to join sentences (' ' for one paragraph, '\n' for new lines).
    """
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(source_dir):
        if not filename.endswith(".txt"):
            continue

        src_path = os.path.join(source_dir, filename)
        with open(src_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Collect all lines that start with "#"
        sentences = []
        for line in lines:
            line = line.strip()
            if line.startswith("#"):
                sentence = line.lstrip("#").strip()
                sentences.append(sentence)

        # Join all sentences into one paragraph
        paragraph = join_with.join(sentences)

        # Save to new file with same name inside output_dir
        dest_path = os.path.join(output_dir, filename)
        with open(dest_path, "w", encoding="utf-8") as out:
            out.write(paragraph)

        print(f"Processed {filename} → {dest_path}")

extract_input_discourse(
    source_dir=r"Gold_data",
    output_dir=r"Input_discourse",
    join_with=" "   # or "\n" if you want each sentence on a new line
)
