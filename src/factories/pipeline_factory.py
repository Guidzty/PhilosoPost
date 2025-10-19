from typing import Literal

from src.generators.content_generator import ContentGenerator, GeminiContentGenerator
from src.validators.content_validator import ContentValidator, PhilosophicalContentValidator
from src.renderers.carousel_renderer import CarouselRenderer, PillowCarouselRenderer
from src.publishers.instagram_publisher import Publisher, InstagramPublisher, MockPublisher
from src.storage.file_storage import Storage, LocalStorage


class PipelineFactory:
    """
    Factory para criar componentes do pipeline de geração e publicação
    
    Permite substituir implementações sem alterar o pipeline principal
    """
    
    @staticmethod
    def create_generator(generator_type: Literal["gemini"] = "gemini") -> ContentGenerator:
        """Cria gerador de conteúdo"""
        if generator_type == "gemini":
            return GeminiContentGenerator()
        else:
            raise ValueError(f"Tipo de gerador desconhecido: {generator_type}")
    
    @staticmethod
    def create_validator(
        validator_type: Literal["philosophical"] = "philosophical"
    ) -> ContentValidator:
        """Cria validador de conteúdo"""
        if validator_type == "philosophical":
            return PhilosophicalContentValidator()
        else:
            raise ValueError(f"Tipo de validador desconhecido: {validator_type}")
    
    @staticmethod
    def create_renderer(
        renderer_type: Literal["pillow"] = "pillow"
    ) -> CarouselRenderer:
        """Cria renderizador de carrossel"""
        if renderer_type == "pillow":
            return PillowCarouselRenderer()
        else:
            raise ValueError(f"Tipo de renderizador desconhecido: {renderer_type}")
    
    @staticmethod
    def create_publisher(
        publisher_type: Literal["instagram", "mock"] = "mock"
    ) -> Publisher:
        """Cria publisher para plataforma de destino"""
        if publisher_type == "instagram":
            return InstagramPublisher()
        elif publisher_type == "mock":
            return MockPublisher()
        else:
            raise ValueError(f"Tipo de publisher desconhecido: {publisher_type}")
    
    @staticmethod
    def create_storage(
        storage_type: Literal["local", "s3"] = "local",
        **kwargs
    ) -> Storage:
        """Cria storage para arquivos"""
        if storage_type == "local":
            base_dir = kwargs.get("base_dir", "output/images")
            return LocalStorage(base_dir=base_dir)
        elif storage_type == "s3":
            raise NotImplementedError("S3Storage será implementado na próxima fase")
        else:
            raise ValueError(f"Tipo de storage desconhecido: {storage_type}")
