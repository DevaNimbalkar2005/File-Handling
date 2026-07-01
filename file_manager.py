import chardet
from PyPDF2 import PdfReader
from docx import Document
from openpyxl import load_workbook

class FileManager:

    def _read_pdf(self, path):
        try:
            reader = PdfReader(path)
            pages = [page.extract_text() or "" for page in reader.pages]
            text = "\n\n".join(pages).strip()
            return text if text else "ERROR: PDF contains no extractable text"
        except Exception as e:
            return f"ERROR: PDF read failed: {e}"

    def _read_docx(self, path):
        try:
            doc = Document(path)
            paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
            text = "\n\n".join(paragraphs).strip()
            return text if text else "ERROR: Word document contains no extractable text"
        except Exception as e:
            return f"ERROR: DOCX read failed: {e}"

    def _read_xlsx(self, path):
        try:
            workbook = load_workbook(path, read_only=True, data_only=True)
            sheets_text = []
            for sheet_name in workbook.sheetnames:
                sheet = workbook[sheet_name]
                rows = []
                for row in sheet.iter_rows(values_only=True):
                    row_values = [str(cell) if cell is not None else "" for cell in row]
                    rows.append("\t".join(row_values).rstrip())
                if rows:
                    sheets_text.append(f"Sheet: {sheet_name}\n" + "\n".join(rows))
            text = "\n\n".join(sheets_text).strip()
            return text if text else "ERROR: Excel workbook contains no extractable text"
        except Exception as e:
            return f"ERROR: XLSX read failed: {e}"

    def read_file(self, path):
        try:
            lower_path = path.lower()
            if lower_path.endswith('.pdf'):
                return self._read_pdf(path)
            if lower_path.endswith('.docx'):
                return self._read_docx(path)
            if lower_path.endswith('.xlsx'):
                return self._read_xlsx(path)

            # Read file in binary mode
            with open(path, 'rb') as file:
                raw_data = file.read()

            # Detect encoding
            detected = chardet.detect(raw_data)
            encoding = detected.get('encoding')

            if not encoding:
                encoding = 'utf-8'

            # Decode safely (NO CRASH)
            text = raw_data.decode(encoding, errors='replace')

            return text

        except FileNotFoundError:
            return "ERROR: File Not Found"

        except PermissionError:
            return "ERROR: Permission Denied"

        except Exception as e:
            return f"ERROR: {str(e)}"


    def write_file(self, path, content):
        try:
            with open(path, 'w', encoding='utf-8') as file:
                file.write(content)
            return "File Saved Successfully"

        except Exception as e:
            return f"ERROR: {str(e)}"