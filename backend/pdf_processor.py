
import pymupdf


def extract_text_from_pdf(pdf_path):
    """
    Extract text from an uploaded PDF resume.
    """

    extracted_text = ""

    try:
        document = pymupdf.open(pdf_path)

        for page in document:
            extracted_text += page.get_text()

        document.close()

        return extracted_text.strip()

    except Exception as error:
        print(f"PDF Processing Error: {error}")
        return ""
