from abc import ABC, abstractmethod
from typing import List, Tuple, Union, Optional
from PIL import Image, ImageDraw, ImageFont
from PIL.ImageFont import FreeTypeFont
import textwrap
import os

from src.models.content import PhilosophicalContent


class CarouselRenderer(ABC):
    """Interface abstrata para renderizadores de carrossel"""
    
    @abstractmethod
    def render(self, content: PhilosophicalContent, output_dir: str) -> List[str]:
        """
        Renderiza carrossel visual
        
        Returns:
            List[str]: Caminhos dos arquivos de imagem gerados
        """
        pass


class PillowCarouselRenderer(CarouselRenderer):
    """Renderizador de carrosséis usando Pillow (PIL)"""
    
    WIDTH = 1080
    HEIGHT = 1350
    BACKGROUND_COLOR = (20, 20, 30)
    TEXT_COLOR = (255, 255, 255)
    ACCENT_COLOR = (100, 150, 255)
    QUOTE_COLOR = (200, 200, 220)
    
    PADDING = 80
    
    def __init__(self):
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        self._load_fonts()
    
    def _load_fonts(self):
        """Carrega fontes para renderização"""
        try:
            self.font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
            self.font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 48)
            self.font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
            self.font_tiny = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        except Exception as e:
            print(f"Aviso: Não foi possível carregar fontes TrueType: {e}")
            self.font_large = ImageFont.load_default()
            self.font_medium = ImageFont.load_default()
            self.font_small = ImageFont.load_default()
            self.font_tiny = ImageFont.load_default()
    
    def render(self, content: PhilosophicalContent, output_dir: str) -> List[str]:
        """
        Renderiza 5 slides do carrossel:
        1. Hook
        2. Definição
        3. Exemplo
        4. Aplicação
        5. Citação
        """
        os.makedirs(output_dir, exist_ok=True)
        
        image_paths = []
        
        slides = [
            ("HOOK", content.hook, self.ACCENT_COLOR),
            ("DEFINIÇÃO", content.definition, self.TEXT_COLOR),
            ("EXEMPLO", content.example, self.TEXT_COLOR),
            ("APLICAÇÃO", content.application, self.TEXT_COLOR),
            ("", f'"{content.quote}"\n\n— {content.quote_author}', self.QUOTE_COLOR)
        ]
        
        for i, (title, text, text_color) in enumerate(slides):
            image_path = os.path.join(output_dir, f"slide_{i+1}.png")
            
            if i == 4:
                self._render_quote_slide(text, content.quote_author, image_path)
            else:
                self._render_text_slide(title, text, text_color, image_path)
            
            image_paths.append(image_path)
        
        return image_paths
    
    def _render_text_slide(self, title: str, text: str, text_color: Tuple[int, int, int], output_path: str):
        """Renderiza slide com título e texto"""
        img = Image.new('RGB', (self.WIDTH, self.HEIGHT), self.BACKGROUND_COLOR)
        draw = ImageDraw.Draw(img)
        
        y_position = self.PADDING + 100
        
        if title:
            draw.text(
                (self.PADDING, y_position),
                title,
                fill=self.ACCENT_COLOR,
                font=self.font_tiny
            )
            y_position += 120
        
        wrapped_text = self._wrap_text(text, self.font_medium, self.WIDTH - 2 * self.PADDING)
        
        for line in wrapped_text:
            draw.text(
                (self.PADDING, y_position),
                line,
                fill=text_color,
                font=self.font_medium
            )
            y_position += 70
        
        draw.rectangle(
            [(self.PADDING, self.HEIGHT - 100), (self.WIDTH - self.PADDING, self.HEIGHT - 95)],
            fill=self.ACCENT_COLOR
        )
        
        img.save(output_path, 'PNG', quality=95)
    
    def _render_quote_slide(self, quote_text: str, author: str, output_path: str):
        """Renderiza slide de citação com formatação especial"""
        img = Image.new('RGB', (self.WIDTH, self.HEIGHT), self.BACKGROUND_COLOR)
        draw = ImageDraw.Draw(img)
        
        quote_parts = quote_text.split('\n\n—')
        quote = quote_parts[0].replace('"', '')
        
        y_position = self.HEIGHT // 2 - 200
        
        draw.text(
            (self.PADDING, y_position - 100),
            '"',
            fill=self.ACCENT_COLOR,
            font=self.font_large
        )
        
        wrapped_quote = self._wrap_text(quote, self.font_medium, self.WIDTH - 2 * self.PADDING)
        
        for line in wrapped_quote:
            draw.text(
                (self.PADDING, y_position),
                line,
                fill=self.QUOTE_COLOR,
                font=self.font_medium
            )
            y_position += 70
        
        y_position += 50
        draw.text(
            (self.PADDING, y_position),
            f"— {author}",
            fill=self.ACCENT_COLOR,
            font=self.font_small
        )
        
        img.save(output_path, 'PNG', quality=95)
    
    def _wrap_text(self, text: str, font: Optional[Union[FreeTypeFont, ImageFont.ImageFont]], max_width: int) -> List[str]:
        """Quebra texto em múltiplas linhas para caber na largura máxima"""
        if font is None:
            return [text]
        
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = font.getbbox(test_line)
            width = bbox[2] - bbox[0]
            
            if width <= max_width:
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines
