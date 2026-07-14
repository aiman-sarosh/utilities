"""
Remove password protection from a PDF file using PyMuPDF (fitz).

Usage:
    python pdf_pswd_remover.py input.pdf output.pdf mypassword

Requires:
    pip install PyMuPDF --break-system-packages
"""

import sys
import fitz  # PyMuPDF


def remove_pdf_password(input_path: str, output_path: str, password: str) -> None:
    doc = fitz.open(input_path)

    if doc.is_encrypted:
        success = doc.authenticate(password)
        if not success:
            raise ValueError("Incorrect password — could not decrypt the PDF.")

    # Saving without encryption removes password protection
    doc.save(output_path, encryption=fitz.PDF_ENCRYPT_NONE)
    doc.close()

    print(f"Password removed. Saved unlocked copy to: {output_path}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python pdf_pswd_remover.py <input.pdf> <output.pdf> <password>")
        sys.exit(1)

    input_pdf, output_pdf, pdf_password = sys.argv[1], sys.argv[2], sys.argv[3]
    remove_pdf_password(input_pdf, output_pdf, pdf_password)