#!/usr/bin/env python3
"""
Jarvis Compares - Engineering Document Comparison Tool with RED Rectangle Markup
Compares old and revised engineering documents (PDF, JPEG) and marks changes with RED rectangles.
Handles P&ID shapes, tables, formulas, text, vectors, and images.

Docker Version - Optimized for containerized deployment
"""

import argparse
import os
import sys
from pathlib import Path
from typing import List, Tuple, Dict
import json

try:
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    from pdf2image import convert_from_path
    import pdfplumber
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.utils import ImageReader
    from reportlab.lib import colors
    from reportlab.platypus import Table, TableStyle
    import pandas as pd
    from difflib import SequenceMatcher
    import img2pdf
except ImportError as e:
    print(f"ERROR: Missing required library: {e}")
    print("\nPlease install dependencies:")
    print("pip install opencv-python-headless pillow pdf2image pdfplumber reportlab pandas img2pdf")
    sys.exit(1)


class EngineeringDocComparator:
    """Compares engineering documents and marks changes with RED rectangles."""
    
    def __init__(self, old_doc: str, new_doc: str, output_dir: str = "/output",
                 dpi: int = None, sensitivity: float = None):
        self.old_doc = Path(old_doc)
        self.new_doc = Path(new_doc)
        self.output_dir = Path(output_dir)
        
        # Get DPI and sensitivity from environment or use defaults
        self.dpi = dpi or int(os.getenv('DEFAULT_DPI', '200'))
        self.sensitivity = sensitivity or float(os.getenv('DEFAULT_SENSITIVITY', '0.15'))
        
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Rectangle markup settings
        self.rectangle_color = (255, 0, 0)  # RED color
        self.rectangle_thickness = 5  # Bold thickness
        self.rectangle_padding = 5  # Minimal padding around change area
        
    def load_document(self, doc_path: Path) -> List[np.ndarray]:
        """Load document as list of images (one per page)."""
        ext = doc_path.suffix.lower()
        
        if ext == '.pdf':
            return self._load_pdf(doc_path)
        elif ext in ['.jpg', '.jpeg', '.png', '.tiff', '.bmp']:
            return self._load_image(doc_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
    
    def _load_pdf(self, pdf_path: Path) -> List[np.ndarray]:
        """Convert PDF pages to images."""
        print(f"Converting PDF to images (DPI={self.dpi})...")
        images = convert_from_path(str(pdf_path), dpi=self.dpi)
        return [np.array(img) for img in images]
    
    def _load_image(self, img_path: Path) -> List[np.ndarray]:
        """Load single image file."""
        img = cv2.imread(str(img_path))
        if img is None:
            raise ValueError(f"Cannot load image: {img_path}")
        return [cv2.cvtColor(img, cv2.COLOR_BGR2RGB)]
    
    def extract_text_content(self, doc_path: Path) -> List[Dict]:
        """Extract text content from PDF using pdfplumber."""
        if doc_path.suffix.lower() != '.pdf':
            return []
        
        text_data = []
        try:
            with pdfplumber.open(str(doc_path)) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text() or ""
                    tables = page.extract_tables() or []
                    text_data.append({
                        'page': page_num,
                        'text': text,
                        'tables': tables
                    })
        except Exception as e:
            print(f"Warning: Could not extract text: {e}")
        
        return text_data
    
    def compare_text(self, old_text_data: List[Dict], new_text_data: List[Dict]) -> List[Dict]:
        """Compare text content between documents."""
        changes = []
        max_pages = max(len(old_text_data), len(new_text_data))
        
        for page_num in range(max_pages):
            old_page = old_text_data[page_num] if page_num < len(old_text_data) else {'text': '', 'tables': []}
            new_page = new_text_data[page_num] if page_num < len(new_text_data) else {'text': '', 'tables': []}
            
            # Compare text
            if old_page['text'] != new_page['text']:
                similarity = SequenceMatcher(None, old_page['text'], new_page['text']).ratio()
                changes.append({
                    'page': page_num + 1,
                    'type': 'text_change',
                    'similarity': similarity,
                    'old_text': old_page['text'][:200],
                    'new_text': new_page['text'][:200]
                })
            
            # Compare tables
            if old_page['tables'] != new_page['tables']:
                changes.append({
                    'page': page_num + 1,
                    'type': 'table_change',
                    'old_tables': len(old_page['tables']),
                    'new_tables': len(new_page['tables'])
                })
        
        return changes
    
    def detect_visual_changes(self, old_img: np.ndarray, new_img: np.ndarray) -> Tuple[np.ndarray, List[Tuple]]:
        """Detect visual changes between two images and return change regions."""
        # Resize images to same dimensions if needed
        if old_img.shape != new_img.shape:
            h = max(old_img.shape[0], new_img.shape[0])
            w = max(old_img.shape[1], new_img.shape[1])
            old_img = cv2.resize(old_img, (w, h))
            new_img = cv2.resize(new_img, (w, h))
        
        # Convert to grayscale
        old_gray = cv2.cvtColor(old_img, cv2.COLOR_RGB2GRAY)
        new_gray = cv2.cvtColor(new_img, cv2.COLOR_RGB2GRAY)
        
        # Compute absolute difference
        diff = cv2.absdiff(old_gray, new_gray)
        
        # Apply threshold to detect changes
        _, thresh = cv2.threshold(diff, int(255 * self.sensitivity), 255, cv2.THRESH_BINARY)
        
        # Morphological operations to connect nearby changes
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
        dilated = cv2.dilate(thresh, kernel, iterations=2)
        
        # Find contours of changed regions
        contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Filter small contours
        min_area = (old_img.shape[0] * old_img.shape[1]) * 0.0001  # 0.01% of image
        change_regions = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > min_area:
                x, y, w, h = cv2.boundingRect(contour)
                # Add minimal padding
                x = max(0, x - self.rectangle_padding)
                y = max(0, y - self.rectangle_padding)
                w = min(old_img.shape[1] - x, w + 2 * self.rectangle_padding)
                h = min(old_img.shape[0] - y, h + 2 * self.rectangle_padding)
                change_regions.append((x, y, w, h))
        
        return diff, change_regions
    
    def draw_rectangle(self, img: np.ndarray, x: int, y: int, w: int, h: int) -> np.ndarray:
        """Draw a RED rectangle around a change region."""
        # Convert to PIL for easier drawing
        pil_img = Image.fromarray(img)
        draw = ImageDraw.Draw(pil_img)
        
        # Draw rectangle with bold red lines
        # Draw multiple times for bold effect
        for offset in range(self.rectangle_thickness):
            draw.rectangle(
                [x - offset, y - offset, x + w + offset, y + h + offset],
                outline=self.rectangle_color,
                width=1
            )
        
        return np.array(pil_img)
    
    def mark_changes_with_rectangles(self, img: np.ndarray, change_regions: List[Tuple]) -> np.ndarray:
        """Mark all change regions with RED rectangles."""
        result = img.copy()
        for x, y, w, h in change_regions:
            result = self.draw_rectangle(result, x, y, w, h)
        return result
    
    def create_side_by_side_comparison(self, old_img: np.ndarray, new_img: np.ndarray,
                                      marked_img: np.ndarray, page_num: int) -> np.ndarray:
        """Create side-by-side comparison with original, revised, and marked versions."""
        h, w = old_img.shape[:2]
        
        # Create canvas for three images side by side
        canvas_width = w * 3 + 60
        canvas_height = h + 100
        canvas_img = np.ones((canvas_height, canvas_width, 3), dtype=np.uint8) * 255
        
        # Add labels
        pil_canvas = Image.fromarray(canvas_img)
        draw = ImageDraw.Draw(pil_canvas)
        
        # Try to load a nice font, fallback to default
        try:
            font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        except:
            try:
                font = ImageFont.load_default()
            except:
                font = None
        
        # Place images
        canvas_img = np.array(pil_canvas)
        canvas_img[80:80+h, 10:10+w] = old_img
        canvas_img[80:80+h, w+30:w+30+w] = new_img
        canvas_img[80:80+h, 2*w+50:2*w+50+w] = marked_img
        
        # Add text labels
        pil_canvas = Image.fromarray(canvas_img)
        draw = ImageDraw.Draw(pil_canvas)
        draw.text((10, 30), f"Page {page_num} - Original", fill=(0, 0, 0), font=font)
        draw.text((w+30, 30), f"Page {page_num} - Revised", fill=(0, 0, 0), font=font)
        draw.text((2*w+50, 30), f"Page {page_num} - Changes Marked", fill=(255, 0, 0), font=font)
        
        return np.array(pil_canvas)
    
    def save_comparison_report(self, text_changes: List[Dict], visual_changes: Dict):
        """Save detailed comparison report to Excel."""
        report_data = []
        
        # Add text changes
        for change in text_changes:
            report_data.append({
                'Page': change['page'],
                'Change Type': change['type'],
                'Details': f"Similarity: {change.get('similarity', 0):.2f}",
                'Old Content': change.get('old_text', '')[:100],
                'New Content': change.get('new_text', '')[:100]
            })
        
        # Add visual changes
        for page_num, regions in visual_changes.items():
            if regions:
                report_data.append({
                    'Page': page_num,
                    'Change Type': 'visual_change',
                    'Details': f"{len(regions)} regions changed",
                    'Old Content': '',
                    'New Content': ''
                })
        
        df = pd.DataFrame(report_data)
        report_path = self.output_dir / "comparison_report.xlsx"
        df.to_excel(report_path, index=False, engine='openpyxl')
        print(f"📊 Comparison report saved: {report_path}")
        
        return report_path
    
    def compare(self) -> Tuple[Path, Path]:
        """Main comparison workflow."""
        print("🤖 Jarvis Compares - Engineering Document Comparison Tool")
        print("=" * 60)
        
        # Load documents
        print(f"\n📄 Loading documents...")
        print(f"  Old: {self.old_doc}")
        print(f"  New: {self.new_doc}")
        
        old_images = self.load_document(self.old_doc)
        new_images = self.load_document(self.new_doc)
        
        print(f"  Loaded {len(old_images)} pages from old document")
        print(f"  Loaded {len(new_images)} pages from new document")
        
        # Extract text content
        print("\n📝 Extracting text and table content...")
        old_text = self.extract_text_content(self.old_doc)
        new_text = self.extract_text_content(self.new_doc)
        text_changes = self.compare_text(old_text, new_text)
        print(f"  Found {len(text_changes)} text/table changes")
        
        # Visual comparison
        print("\n🎨 Performing visual comparison...")
        comparison_pages = []
        visual_changes = {}
        
        max_pages = max(len(old_images), len(new_images))
        for page_num in range(max_pages):
            print(f"  Processing page {page_num + 1}/{max_pages}...", end='\r')
            
            # Get page images (use blank if page doesn't exist)
            old_img = old_images[page_num] if page_num < len(old_images) else \
                     np.ones_like(new_images[0]) * 255
            new_img = new_images[page_num] if page_num < len(new_images) else \
                     np.ones_like(old_images[0]) * 255
            
            # Detect changes
            diff, change_regions = self.detect_visual_changes(old_img, new_img)
            visual_changes[page_num + 1] = change_regions
            
            # Mark changes with RED rectangles
            if change_regions:
                marked_img = self.mark_changes_with_rectangles(new_img, change_regions)
            else:
                marked_img = new_img.copy()
            
            # Create comparison view
            comparison_page = self.create_side_by_side_comparison(
                old_img, new_img, marked_img, page_num + 1
            )
            comparison_pages.append(comparison_page)
        
        print(f"\n  Visual comparison complete: {sum(len(r) for r in visual_changes.values())} change regions found")
        
        # Save results
        print("\n💾 Saving results...")
        
        # Save comparison PDF
        pdf_path = self.output_dir / "comparison_marked.pdf"
        pil_images = [Image.fromarray(page) for page in comparison_pages]
        pil_images[0].save(
            pdf_path,
            save_all=True,
            append_images=pil_images[1:],
            resolution=self.dpi
        )
        print(f"  ✅ Marked PDF saved: {pdf_path}")
        
        # Save report
        report_path = self.save_comparison_report(text_changes, visual_changes)
        
        print("\n✅ Comparison complete!")
        print(f"\nResults:")
        print(f"  - Marked PDF: {pdf_path}")
        print(f"  - Excel Report: {report_path}")
        print(f"  - Total changes: {len(text_changes) + sum(len(r) for r in visual_changes.values())}")
        
        return pdf_path, report_path


def main():
    parser = argparse.ArgumentParser(
        description='Compare engineering documents and mark changes with RED rectangles',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Basic comparison
  python compare_engineering_docs.py /input/old.pdf /input/new.pdf
  
  # High resolution
  python compare_engineering_docs.py /input/old.pdf /input/new.pdf --dpi 300
  
  # More sensitive detection
  python compare_engineering_docs.py /input/old.pdf /input/new.pdf --sensitivity 0.10
  
  # Custom output directory
  python compare_engineering_docs.py /input/old.pdf /input/new.pdf --output-dir /output/project1
        '''
    )
    parser.add_argument('old_doc', help='Path to old/original document (PDF or image)')
    parser.add_argument('new_doc', help='Path to new/revised document (PDF or image)')
    parser.add_argument('--output-dir', default='/output',
                       help='Output directory for results (default: /output)')
    parser.add_argument('--dpi', type=int, default=None,
                       help='DPI for PDF to image conversion (default: from environment or 200)')
    parser.add_argument('--sensitivity', type=float, default=None,
                       help='Change detection sensitivity 0.0-1.0 (default: from environment or 0.15, lower=more sensitive)')
    
    args = parser.parse_args()
    
    comparator = EngineeringDocComparator(
        args.old_doc,
        args.new_doc,
        args.output_dir,
        args.dpi,
        args.sensitivity
    )
    
    try:
        comparator.compare()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
