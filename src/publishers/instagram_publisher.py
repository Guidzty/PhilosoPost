from abc import ABC, abstractmethod
from typing import List, Optional
import requests
import time
import os

from src.models.content import PublicationResult, PhilosophicalContent


class Publisher(ABC):
    """Interface abstrata para publishers"""
    
    @abstractmethod
    def publish(
        self, 
        content: PhilosophicalContent, 
        image_paths: List[str]
    ) -> PublicationResult:
        """Publica conteúdo em uma plataforma"""
        pass


class InstagramPublisher(Publisher):
    """Publisher para Instagram usando Graph API"""
    
    GRAPH_API_VERSION = "v21.0"
    BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"
    
    def __init__(self):
        self.access_token = os.environ.get("INSTAGRAM_ACCESS_TOKEN")
        self.instagram_account_id = os.environ.get("INSTAGRAM_ACCOUNT_ID")
        
        if not self.access_token:
            raise ValueError("INSTAGRAM_ACCESS_TOKEN não encontrada")
        if not self.instagram_account_id:
            raise ValueError("INSTAGRAM_ACCOUNT_ID não encontrada")
    
    def publish(
        self, 
        content: PhilosophicalContent, 
        image_paths: List[str]
    ) -> PublicationResult:
        """
        Publica carrossel no Instagram usando Graph API
        
        Processo:
        1. Cria container de mídia para cada imagem
        2. Cria container de carrossel com todos os containers
        3. Publica o carrossel
        """
        
        try:
            media_ids = self._create_media_containers(image_paths, content.alt_texts)
            
            carousel_id = self._create_carousel_container(media_ids, content)
            
            post_result = self._publish_carousel(carousel_id)
            
            return PublicationResult(
                success=True,
                content_id=content.topic,
                instagram_media_id=post_result.get("id"),
                instagram_post_url=f"https://www.instagram.com/p/{post_result.get('id')}/",
                image_paths=image_paths
            )
            
        except Exception as e:
            return PublicationResult(
                success=False,
                content_id=content.topic,
                error_message=str(e),
                image_paths=image_paths
            )
    
    def _create_media_containers(
        self, 
        image_paths: List[str], 
        alt_texts: List[str]
    ) -> List[str]:
        """
        Cria containers de mídia para cada imagem do carrossel
        
        IMPORTANTE: As imagens devem estar acessíveis via URL público.
        Para ambiente local, será necessário usar serviço como S3 ou similar.
        """
        media_ids = []
        
        for i, (image_path, alt_text) in enumerate(zip(image_paths, alt_texts)):
            url = f"{self.BASE_URL}/{self.instagram_account_id}/media"
            
            image_url = self._get_public_url(image_path)
            
            params = {
                "image_url": image_url,
                "is_carousel_item": True,
                "access_token": self.access_token
            }
            
            response = requests.post(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            media_ids.append(data["id"])
            
            time.sleep(1)
        
        return media_ids
    
    def _create_carousel_container(
        self, 
        media_ids: List[str], 
        content: PhilosophicalContent
    ) -> str:
        """Cria container do carrossel com todos os itens de mídia"""
        url = f"{self.BASE_URL}/{self.instagram_account_id}/media"
        
        caption = self._format_caption(content)
        
        params = {
            "media_type": "CAROUSEL",
            "children": ",".join(media_ids),
            "caption": caption,
            "access_token": self.access_token
        }
        
        response = requests.post(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        return data["id"]
    
    def _publish_carousel(self, carousel_id: str) -> dict:
        """Publica o carrossel no Instagram"""
        url = f"{self.BASE_URL}/{self.instagram_account_id}/media_publish"
        
        params = {
            "creation_id": carousel_id,
            "access_token": self.access_token
        }
        
        response = requests.post(url, params=params)
        response.raise_for_status()
        
        return response.json()
    
    def _get_public_url(self, local_path: str) -> str:
        """
        Converte caminho local em URL pública
        
        NOTA: Em produção, você precisará:
        1. Fazer upload da imagem para S3/Cloud Storage
        2. Retornar URL presignada ou pública
        
        Esta implementação usa placeholder para demonstração.
        """
        raise NotImplementedError(
            "Para publicação real no Instagram, você precisa:\n"
            "1. Fazer upload das imagens para S3 ou serviço similar\n"
            "2. Obter URLs públicas acessíveis pela API do Instagram\n"
            "3. Implementar S3Storage e integrar aqui\n\n"
            f"Caminho local: {local_path}"
        )
    
    def _format_caption(self, content: PhilosophicalContent) -> str:
        """Formata legenda com caption e hashtags"""
        hashtags = " ".join(content.hashtags)
        return f"{content.caption}\n\n{hashtags}"


class MockPublisher(Publisher):
    """Mock publisher para testes locais (não publica realmente)"""
    
    def __init__(self, output_dir: str = "output/logs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def publish(
        self, 
        content: PhilosophicalContent, 
        image_paths: List[str]
    ) -> PublicationResult:
        """Simula publicação salvando informações em arquivo de log"""
        
        import json
        from datetime import datetime
        
        log_file = os.path.join(
            self.output_dir, 
            f"publication_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        
        publication_data = {
            "timestamp": datetime.now().isoformat(),
            "topic": content.topic,
            "caption": content.caption,
            "hashtags": content.hashtags,
            "image_paths": image_paths,
            "alt_texts": content.alt_texts,
            "status": "MOCK_PUBLISHED"
        }
        
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump(publication_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ [MOCK] Publicação simulada salva em: {log_file}")
        print(f"📝 Tópico: {content.topic}")
        print(f"🖼️  Imagens: {len(image_paths)}")
        
        return PublicationResult(
            success=True,
            content_id=content.topic,
            instagram_media_id="MOCK_MEDIA_ID",
            instagram_post_url=f"https://instagram.com/p/MOCK_{int(time.time())}/",
            image_paths=image_paths
        )
