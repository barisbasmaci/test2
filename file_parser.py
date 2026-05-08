import pandas as pd
from PyPDF2 import PdfReader

def parse_uploaded_file(file):
    if file.name.endswith('.csv'):
        return pd.read_csv(file)

    elif file.name.endswith('.xlsx'):
        return pd.read_excel(file)

    elif file.name.endswith('.pdf'):
        reader = PdfReader(file)
        text = ''

        for page in reader.pages:
            text += page.extract_text()

        return pd.DataFrame({"PDF_Content": [text]})

    return None