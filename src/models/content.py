from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class PhilosophicalContent(BaseModel):
    """Modelo de dados para conteúdo filosófico estruturado"""
    
    hook: str = Field(..., description="Frase de impacto inicial para capturar atenção")
    definition: str = Field(..., description="Definição do conceito filosófico")
    example: str = Field(..., description="Exemplo prático ou metáfora ilustrativa")
    application: str = Field(..., description="Aplicação do conceito no dia a dia")
    quote: str = Field(..., max_length=250, description="Citação filosófica relevante")
    quote_author: str = Field(..., description="Autor da citação com referência")
    
    caption: str = Field(..., description="Legenda para o post do Instagram")
    hashtags: List[str] = Field(default_factory=list, description="Hashtags relevantes")
    alt_texts: List[str] = Field(..., min_length=5, max_length=5, description="Alt-text para cada slide")
    
    topic: str = Field(..., description="Tópico filosófico abordado")
    timestamp: datetime = Field(default_factory=datetime.now, description="Data de geração")
    
    class Config:
        json_schema_extra = {
            "example": {
                "hook": "E se tudo que você sabe for apenas uma sombra da verdade?",
                "definition": "O Mito da Caverna ilustra como nossa percepção da realidade pode ser limitada",
                "example": "Imagine viver em uma caverna vendo apenas sombras na parede",
                "application": "Questione suas certezas e busque conhecimento além do óbvio",
                "quote": "A educação é o processo de mover-se das trevas para a luz",
                "quote_author": "Platão, A República",
                "caption": "Reflexões sobre percepção e realidade",
                "hashtags": ["#filosofia", "#platao", "#reflexao"],
                "alt_texts": ["Texto: E se tudo que você sabe...", "...", "...", "...", "..."],
                "topic": "Epistemologia - Mito da Caverna"
            }
        }


class PublicationResult(BaseModel):
    """Resultado de uma publicação no Instagram"""
    
    success: bool
    content_id: str
    instagram_media_id: Optional[str] = None
    instagram_post_url: Optional[str] = None
    error_message: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    image_paths: List[str] = Field(default_factory=list)
