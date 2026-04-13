import os
import logging
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, ArrayObject

logger = logging.getLogger(__name__)

class WatermarkRemover:
    def __init__(self, target_domain="gamma.app"):
        self.target_domain = target_domain

    def clean_pdf_from_target_domain(self, pdf_path, output_path):
        """
        Cleans PDF from target domain elements using pypdf (pure Python).
        This avoids DLL load issues with PyMuPDF on restricted systems.
        """
        try:
            reader = PdfReader(pdf_path)
            writer = PdfWriter()

            total_links_removed = 0
            total_images_removed = 0

            for page_num, page in enumerate(reader.pages):
                # 1. Remove Links
                if "/Annots" in page:
                    annots = page["/Annots"]
                    new_annots = []
                    
                    # If it's an Array of references
                    if isinstance(annots, list):
                        for annot in annots:
                            obj = annot.get_object()
                            should_remove = False
                            if "/A" in obj and "/URI" in obj["/A"]:
                                uri = obj["/A"]["/URI"].lower()
                                if self.target_domain in uri:
                                    should_remove = True
                            
                            if should_remove:
                                total_links_removed += 1
                                logger.info(f"Removed link on page {page_num + 1}: {uri}")
                            else:
                                new_annots.append(annot)
                                
                        # Update annotations
                        if new_annots:
                            page.get_object()[NameObject("/Annots")] = ArrayObject(new_annots)
                        else:
                            # If no annotations left, remove the key
                            if NameObject("/Annots") in page.get_object():
                                del page.get_object()[NameObject("/Annots")]
                
                # 2. Attempt to remove "Gamma" images/XObjects
                if "/Resources" in page:
                    resources = page["/Resources"].get_object()
                    if "/XObject" in resources:
                        xobjects = resources["/XObject"].get_object()
                        to_delete = []
                        for name in xobjects:
                            try:
                                obj = xobjects[name].get_object()
                                if obj.get("/Subtype") == "/Image":
                                    width = obj.get("/Width", 0)
                                    height = obj.get("/Height", 0)
                                    # Heuristic: Gamma badge is typically 575x137
                                    if (560 <= width <= 590 and 120 <= height <= 150):
                                        to_delete.append(name)
                                        logger.info(f"MATCHED Gamma badge {name} on page {page_num + 1}")
                            except Exception as e:
                                logger.warning(f"Error checking xobject {name}: {e}")
                            
                        for name in to_delete:
                            try:
                                if name in xobjects:
                                    del xobjects[name]
                                total_images_removed += 1
                                logger.info(f"Successfully removed badge image {name} from page {page_num+1}")
                            except Exception as e:
                                logger.warning(f"Could not delete image {name}: {e}")
                
                writer.add_page(page)

            with open(output_path, "wb") as f:
                writer.write(f)

            return total_images_removed, total_links_removed

        except Exception as e:
            logger.error(f"Error in pypdf processing: {e}")
            raise

    def remove_watermarks(self, pdf_path, images_to_remove_info, output_pdf_path="output_without_watermarks.pdf"):
        """Compatibility with old API"""
        try:
            images_removed, links_removed = self.clean_pdf_from_target_domain(pdf_path, output_pdf_path)
            return output_pdf_path, None
        except Exception as e:
            return None, str(e)
