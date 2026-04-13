from pypdf import PdfReader
import os

pdf_path = "c:/Users/Sulzax_Dev/OneDrive/Desktop/gamma project/gamma/gamma-ai-watermark-remover/outputs/processed_Democracy-and-Civil-Society.pdf"

if os.path.exists(pdf_path):
    reader = PdfReader(pdf_path)
    page = reader.pages[0]
    
    if "/Resources" in page and "/XObject" in page["/Resources"]:
        xobjects = page["/Resources"]["/XObject"].get_object()
        print(f"Total XObjects on Page 1: {len(xobjects)}")
        for name in xobjects:
            obj = xobjects[name].get_object()
            subtype = obj.get("/Subtype", "N/A")
            width = obj.get("/Width", "N/A")
            height = obj.get("/Height", "N/A")
            print(f"Name: {name}, Subtype: {subtype}, Size: {width}x{height}")
else:
    print("File not found.")
