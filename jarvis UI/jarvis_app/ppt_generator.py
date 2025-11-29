"""
JARVIS PowerPoint Generation Module
Automatically generates presentation slides from voice commands and AI responses
"""

import os
from datetime import datetime
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import logging

logger = logging.getLogger(__name__)


class PowerPointGenerator:
    """Generate PowerPoint presentations from command history and AI responses"""

    # JARVIS color scheme
    COLOR_DARK = RGBColor(10, 20, 40)      # #0a1428
    COLOR_GREEN = RGBColor(0, 255, 0)      # #00ff00
    COLOR_LIGHT = RGBColor(245, 245, 245)  # #f5f5f5
    COLOR_ACCENT = RGBColor(255, 152, 0)   # #ff9800

    def __init__(self, output_dir="presentations"):
        """Initialize PowerPoint generator"""
        self.output_dir = output_dir
        self.presentation = None
        self.slide_count = 0
        self._create_output_directory()

    def _create_output_directory(self):
        """Create presentations output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            logger.info(f"Created presentations directory: {self.output_dir}")

    def create_blank_presentation(self, title="JARVIS Presentation", author="JARVIS AI"):
        """Create a new blank presentation"""
        self.presentation = Presentation()
        self.presentation.slide_width = Inches(10)
        self.presentation.slide_height = Inches(7.5)
        self.slide_count = 0
        
        # Add title slide
        self.add_title_slide(title, author)
        logger.info(f"Created new presentation: {title}")
        return self.presentation

    def add_title_slide(self, title, subtitle=""):
        """Add a title slide to the presentation"""
        if self.presentation is None:
            self.create_blank_presentation(title)
            return

        slide_layout = self.presentation.slide_layouts[6]  # Blank layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        # Add dark background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = self.COLOR_DARK
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.word_wrap = True
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(54)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_GREEN
        p.alignment = PP_ALIGN.CENTER
        
        # Add subtitle
        if subtitle:
            subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
            subtitle_frame = subtitle_box.text_frame
            p = subtitle_frame.paragraphs[0]
            p.text = subtitle
            p.font.size = Pt(28)
            p.font.color.rgb = self.COLOR_ACCENT
            p.alignment = PP_ALIGN.CENTER
        
        self.slide_count += 1
        logger.info(f"Added title slide: {title}")

    def add_content_slide(self, title, content_points):
        """Add a content slide with bullet points"""
        if self.presentation is None:
            logger.error("No presentation created. Call create_blank_presentation first.")
            return

        slide_layout = self.presentation.slide_layouts[6]  # Blank layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        # Add dark background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = self.COLOR_DARK
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
        title_frame = title_box.text_frame
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_GREEN
        
        # Add horizontal line
        line = slide.shapes.add_connector(1, Inches(0.5), Inches(1.4), Inches(9.5), Inches(1.4))
        line.line.color.rgb = self.COLOR_GREEN
        line.line.width = Pt(2)
        
        # Add content
        content_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8.5), Inches(5))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        for i, point in enumerate(content_points):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            
            p.text = point
            p.font.size = Pt(20)
            p.font.color.rgb = self.COLOR_LIGHT
            p.level = 0
            p.space_before = Pt(10)
            p.space_after = Pt(10)
        
        self.slide_count += 1
        logger.info(f"Added content slide: {title}")

    def add_command_response_slide(self, command, response):
        """Add a slide showing a voice command and response"""
        slide_layout = self.presentation.slide_layouts[6]  # Blank layout
        slide = self.presentation.slides.add_slide(slide_layout)
        
        # Add background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = self.COLOR_DARK
        
        # Command section
        cmd_label = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(2), Inches(0.4))
        p = cmd_label.text_frame.paragraphs[0]
        p.text = "COMMAND:"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_ACCENT
        
        cmd_box = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(9), Inches(2))
        cmd_frame = cmd_box.text_frame
        cmd_frame.word_wrap = True
        p = cmd_frame.paragraphs[0]
        p.text = f"🎤 {command}"
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_GREEN
        
        # Response section
        resp_label = slide.shapes.add_textbox(Inches(0.5), Inches(3.2), Inches(2), Inches(0.4))
        p = resp_label.text_frame.paragraphs[0]
        p.text = "RESPONSE:"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_ACCENT
        
        resp_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.7), Inches(9), Inches(3.5))
        resp_frame = resp_box.text_frame
        resp_frame.word_wrap = True
        p = resp_frame.paragraphs[0]
        p.text = response
        p.font.size = Pt(16)
        p.font.color.rgb = self.COLOR_LIGHT
        
        self.slide_count += 1
        logger.info(f"Added command/response slide")

    def add_summary_slide(self, title="Summary", items=None):
        """Add a summary/conclusion slide"""
        if items is None:
            items = ["Presentation generated by JARVIS AI", f"Total slides: {self.slide_count}"]
        
        slide_layout = self.presentation.slide_layouts[6]
        slide = self.presentation.slides.add_slide(slide_layout)
        
        # Add background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = self.COLOR_DARK
        
        # Add title
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(9), Inches(1))
        title_frame = title_box.text_frame
        p = title_frame.paragraphs[0]
        p.text = title
        p.font.size = Pt(48)
        p.font.bold = True
        p.font.color.rgb = self.COLOR_GREEN
        p.alignment = PP_ALIGN.CENTER
        
        # Add items
        content_box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(7), Inches(4))
        text_frame = content_box.text_frame
        text_frame.word_wrap = True
        
        for i, item in enumerate(items):
            if i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()
            
            p.text = f"✓ {item}"
            p.font.size = Pt(22)
            p.font.color.rgb = self.COLOR_LIGHT
            p.space_before = Pt(15)
            p.space_after = Pt(15)
        
        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(7), Inches(9), Inches(0.4))
        p = footer_box.text_frame.paragraphs[0]
        p.text = f"Generated by JARVIS v2.1.0 on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        p.font.size = Pt(12)
        p.font.color.rgb = self.COLOR_ACCENT
        p.alignment = PP_ALIGN.CENTER
        
        self.slide_count += 1
        logger.info(f"Added summary slide: {title}")

    def save_presentation(self, filename=None):
        """Save the presentation to a file"""
        if self.presentation is None:
            logger.error("No presentation to save. Create one first.")
            return None

        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"JARVIS_Presentation_{timestamp}.pptx"
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            self.presentation.save(filepath)
            logger.info(f"Presentation saved: {filepath}")
            return filepath
        except Exception as e:
            logger.error(f"Failed to save presentation: {e}")
            return None

    def generate_from_commands(self, commands_list, auto_save=True):
        """Generate a presentation from a list of (command, response) tuples"""
        self.create_blank_presentation(
            title="JARVIS Command Log",
            author="JARVIS AI Assistant"
        )
        
        # Add command/response slides
        for cmd, resp in commands_list:
            self.add_command_response_slide(cmd, resp)
        
        # Add summary
        summary_items = [
            f"Total commands processed: {len(commands_list)}",
            f"Presentation generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "Powered by JARVIS AI v2.1.0"
        ]
        self.add_summary_slide(items=summary_items)
        
        if auto_save:
            return self.save_presentation()
        
        return None

    def generate_report_presentation(self, title, sections, auto_save=True):
        """Generate a report-style presentation from sections"""
        self.create_blank_presentation(title=title, author="JARVIS AI")
        
        # Add sections
        for section_title, content_points in sections:
            self.add_content_slide(section_title, content_points)
        
        # Add summary
        summary_items = [
            f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Total sections: {len(sections)}",
            "Powered by JARVIS AI Assistant"
        ]
        self.add_summary_slide(items=summary_items)
        
        if auto_save:
            return self.save_presentation()
        
        return None

    def list_presentations(self):
        """List all presentations in the output directory"""
        if not os.path.exists(self.output_dir):
            return []
        
        return [f for f in os.listdir(self.output_dir) if f.endswith('.pptx')]


# Example usage function
def example_create_presentation():
    """Example: Create a sample presentation"""
    ppt = PowerPointGenerator()
    
    # Create presentation with commands
    commands = [
        ("What time is it?", "It is currently 2:30 PM"),
        ("Show me the weather", "Current temperature is 72°F with clear skies"),
        ("Create a calculator program", "Calculator program generated and opened in VS Code"),
    ]
    
    filepath = ppt.generate_from_commands(commands)
    print(f"Presentation saved to: {filepath}")


if __name__ == "__main__":
    example_create_presentation()
