from pypdf import PdfReader
from typing import Optional, Dict, List

def extract_text_from_pdf(pdf_path: str) -> Optional[Dict[str, any]]:
    try:
        reader = PdfReader(pdf_path)
        
        if reader.is_encrypted:
            print("Error: PDF is encrypted and cannot be read.")
            return None
        
        pages_text = []
        full_text = ""
        
        for page_num, page in enumerate(reader.pages):
            try:
                text = page.extract_text()
                if text:
                    pages_text.append({
                        "page_number": page_num + 1,
                        "text": text
                    })
                    full_text += text + "\n"
            except Exception as e:
                print(f"Warning: Could not extract text from page {page_num + 1}: {str(e)}")
                continue
        
        if not full_text.strip():
            print("Error: No text could be extracted from the PDF.")
            return None
        
        return {
            "full_text": full_text,
            "pages": pages_text,
            "total_pages": len(reader.pages),
            "extracted_pages": len(pages_text)
        }
        
    except FileNotFoundError:
        print(f"Error: PDF file not found at {pdf_path}")
        return None
    except Exception as e:
        print(f"Error reading PDF: {str(e)}")
        return None
