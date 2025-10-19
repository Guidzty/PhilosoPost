from abc import ABC, abstractmethod
from typing import List, Tuple
import re

from src.models.content import PhilosophicalContent


class ContentValidator(ABC):
    """Interface abstrata para validadores de conteúdo"""
    
    @abstractmethod
    def validate(self, content: PhilosophicalContent) -> Tuple[bool, List[str]]:
        """
        Valida o conteúdo gerado
        
        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_errors)
        """
        pass


class PhilosophicalContentValidator(ContentValidator):
    """Validador de conteúdo filosófico com regras específicas"""
    
    SENSITIVE_WORDS = [
        "trump", "biden", "bolsonaro", "lula", "política", "eleição",
        "partido", "esquerda", "direita", "comunismo", "fascismo",
        "religião", "deus", "jesus", "alá", "buda", "igreja",
        "aborto", "sexo", "drogas", "arma"
    ]
    
    MAX_QUOTE_WORDS = 25
    REQUIRED_ALT_TEXTS = 5
    
    def validate(self, content: PhilosophicalContent) -> Tuple[bool, List[str]]:
        """
        Valida conteúdo filosófico verificando:
        - Citação com máximo 25 palavras
        - Citação com autor e referência
        - Alt-text em todos os slides (5 slides)
        - Ausência de linguagem sensível
        
        Returns:
            Tuple[bool, List[str]]: (is_valid, list_of_errors)
        """
        errors = []
        
        errors.extend(self._validate_quote(content.quote, content.quote_author))
        errors.extend(self._validate_alt_texts(content.alt_texts))
        errors.extend(self._validate_sensitive_content(content))
        errors.extend(self._validate_required_fields(content))
        
        is_valid = len(errors) == 0
        return is_valid, errors
    
    def _validate_quote(self, quote: str, author: str) -> List[str]:
        """Valida citação: máximo 25 palavras e com referência"""
        errors = []
        
        word_count = len(quote.split())
        if word_count > self.MAX_QUOTE_WORDS:
            errors.append(
                f"Citação muito longa: {word_count} palavras "
                f"(máximo {self.MAX_QUOTE_WORDS})"
            )
        
        if not author or len(author.strip()) < 3:
            errors.append("Autor da citação ausente ou inválido")
        
        if "," not in author and "-" not in author:
            errors.append(
                "Citação deve incluir referência (obra/livro). "
                f"Formato esperado: 'Autor, Obra'"
            )
        
        return errors
    
    def _validate_alt_texts(self, alt_texts: List[str]) -> List[str]:
        """Valida presença de alt-text para todos os 5 slides"""
        errors = []
        
        if len(alt_texts) != self.REQUIRED_ALT_TEXTS:
            errors.append(
                f"Número incorreto de alt-texts: {len(alt_texts)} "
                f"(esperado {self.REQUIRED_ALT_TEXTS})"
            )
        
        for i, alt_text in enumerate(alt_texts):
            if not alt_text or len(alt_text.strip()) < 10:
                errors.append(f"Alt-text do slide {i+1} está vazio ou muito curto")
        
        return errors
    
    def _validate_sensitive_content(self, content: PhilosophicalContent) -> List[str]:
        """Filtra linguagem sensível (política, religião, ofensas)"""
        errors = []
        
        all_text = " ".join([
            content.hook,
            content.definition,
            content.example,
            content.application,
            content.quote,
            content.caption
        ]).lower()
        
        found_sensitive = []
        for word in self.SENSITIVE_WORDS:
            if word.lower() in all_text:
                found_sensitive.append(word)
        
        if found_sensitive:
            errors.append(
                f"Conteúdo contém palavras sensíveis: {', '.join(found_sensitive)}"
            )
        
        return errors
    
    def _validate_required_fields(self, content: PhilosophicalContent) -> List[str]:
        """Valida campos obrigatórios não estão vazios"""
        errors = []
        
        required_fields = {
            "hook": content.hook,
            "definition": content.definition,
            "example": content.example,
            "application": content.application,
            "quote": content.quote,
            "quote_author": content.quote_author,
            "caption": content.caption,
            "topic": content.topic
        }
        
        for field_name, field_value in required_fields.items():
            if not field_value or len(str(field_value).strip()) < 3:
                errors.append(f"Campo obrigatório '{field_name}' está vazio ou muito curto")
        
        if len(content.hashtags) < 5:
            errors.append(f"Hashtags insuficientes: {len(content.hashtags)} (mínimo 5)")
        
        return errors
