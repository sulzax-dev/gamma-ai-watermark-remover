import logging
from pypdf import PdfReader

logger = logging.getLogger(__name__)

class WatermarkDetector:
    def __init__(self, target_domain="gamma.app"):
        self.target_domain = target_domain

    def identify_watermarks(self, pdf_path):
        """Identifies elements to remove using pypdf."""
        results = []
        try:
            reader = PdfReader(pdf_path)
            
            for page_num, page in enumerate(reader.pages):
                # Check annotations for links
                if "/Annots" in page:
                    annots = page["/Annots"]
                    if isinstance(annots, list):
                        for annot in annots:
                            obj = annot.get_object()
                            if "/A" in obj and "/URI" in obj["/A"]:
                                uri = obj["/A"]["/URI"].lower()
                                if self.target_domain in uri:
                                    results.append({
                                        "page": page_num,
                                        "type": "target_link",
                                        "url": uri
                                    })
                
                # Check for XObjects (potential images)
                if "/Resources" in page and "/XObject" in page["/Resources"]:
                    xobjects = page["/Resources"]["/XObject"].get_object()
                    for name in xobjects:
                        obj = xobjects[name].get_object()
                        if obj["/Subtype"] == "/Image":
                            # We can't easily confirm it's the logo without fitz's rects
                            # but we can flag it for removal if found.
                            pass

            return results, None

        except Exception as e:
            return [], f"Error searching for elements: {str(e)}"
