"""Watermark detection and removal processors."""

# Avoid aggressive imports in __init__.py to prevent startup crashes 
# if libraries like PyMuPDF (fitz) or lxml are blocked by system policies.
# Use direct module imports or lazy loading instead.

__all__ = [
    "WatermarkDetector",
    "WatermarkRemover",
    "PPTXWatermarkDetector",
    "PPTXWatermarkRemover",
]
