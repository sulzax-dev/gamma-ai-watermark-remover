from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject
import os

pdf_path = "c:/Users/Sulzax_Dev/OneDrive/Desktop/gamma project/gamma/gamma-ai-watermark-remover/outputs/processed_Democracy-and-Civil-Society.pdf"
output_path = "c:/Users/Sulzax_Dev/OneDrive/Desktop/gamma project/gamma/gamma-ai-watermark-remover/outputs/test_removed.pdf"

if os.path.exists(pdf_path):
    reader = PdfReader(pdf_path)
    writer = PdfWriter()

    removed_count = 0
    for page in reader.pages:
        if "/Resources" in page and "/XObject" in page["/Resources"]:
            xobjects = page["/Resources"]["/XObject"].get_object()
            to_delete = []
            for name in xobjects:
                obj = xobjects[name].get_object()
                if obj.get("/Subtype") == "/Image":
                    width = obj.get("/Width", 0)
                    height = obj.get("/Height", 0)
                    # Heuristic for Gamma watermark size
                    if width == 575 and height == 137:
                        to_delete.append(name)
            
            for name in to_delete:
                del xobjects[NameObject(name)]
                removed_count += 1
                print(f"Removed image {name} from page")
        
        writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)
    print(f"Total images removed: {removed_count}")
    print(f"Saved to {output_path}")
else:
    print("File not found.")
