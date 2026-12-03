from pypdf import PdfReader

PDF_PATH = "/Users/suryanshasayth/Pgms/Python/Lectures/3rd_Dec/sample pdf/Comprehensive Guide to Common Illnesses & Symptom Reference.pdf"

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

if __name__ == "__main__":
    text = load_pdf(PDF_PATH)
    print(text[:300]) 