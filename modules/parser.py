import fitz  # PyMuPDF
import pandas as pd
from pathlib import Path


class DocumentParser:
    """
    Handles text extraction from
    PDF
    TXT
    CSV
    """

    def extract_text(self, uploaded_file):

        extension = Path(uploaded_file.name).suffix.lower()

        if extension == ".pdf":
            return self._extract_pdf(uploaded_file)

        elif extension == ".txt":
            return self._extract_txt(uploaded_file)

        elif extension == ".csv":
            return self._extract_csv(uploaded_file)

        else:
            raise ValueError("Unsupported file type.")

    # -----------------------

    def _extract_pdf(self, uploaded_file):

        pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

        text = ""

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text

    # -----------------------

    def _extract_txt(self, uploaded_file):

        return uploaded_file.read().decode("utf-8")

    # -----------------------

    def _extract_csv(self, uploaded_file):

        df = pd.read_csv(uploaded_file)

        return df.to_string(index=False)