import fitz


# loading file
def load_file(file):
    docs = fitz.open(file)
    text = ""

    for doc in docs:
        text += doc.get_text()
    return text
