from src.text_preprocessing import clean_text

def read_file(file_path):
    """
    Reads a text file and returns raw content
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def load_documents(original_path, submitted_path):
    """
    Loads and preprocesses both documents
    """

    # Read raw files
    original_raw = read_file(original_path)
    submitted_raw = read_file(submitted_path)

    # Clean text using preprocessing module
    original_clean = clean_text(original_raw)
    submitted_clean = clean_text(submitted_raw)

    return original_clean, submitted_clean