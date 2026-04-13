from pypdf import PdfReader
import os

pdf_path = "c:/Users/Sulzax_Dev/OneDrive/Desktop/gamma project/gamma/gamma-ai-watermark-remover/outputs/processed_Democracy-and-Civil-Society.pdf"

if os.path.exists(pdf_path):
    reader = PdfReader(pdf_path)
    
    for i, page in enumerate(reader.pages):
        print(f"--- Page {i+1} ---")
        if "/Resources" in page and "/XObject" in page["/Resources"]:
            xobjects = page["/Resources"]["/XObject"].get_object()
            for name in xobjects:
                obj = xobjects[name].get_object()
                if obj.get("/Subtype") == "/Image":
                    width = obj.get("/Width", "N/A")
                    height = obj.get("/Height", "N/A")
                    print(f"  {name}: {width}x{height}")
else:
    print("File not found.")
