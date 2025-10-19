from abc import ABC, abstractmethod
from typing import List
import os
import shutil
from datetime import datetime


class Storage(ABC):
    """Interface abstrata para armazenamento de arquivos"""
    
    @abstractmethod
    def save(self, source_paths: List[str], content_id: str) -> List[str]:
        """
        Salva arquivos no storage
        
        Returns:
            List[str]: URIs ou caminhos dos arquivos salvos
        """
        pass


class LocalStorage(Storage):
    """Armazenamento local de arquivos"""
    
    def __init__(self, base_dir: str = "output/images"):
        self.base_dir = base_dir
        os.makedirs(base_dir, exist_ok=True)
    
    def save(self, source_paths: List[str], content_id: str) -> List[str]:
        """
        Salva arquivos localmente em diretório organizado por data
        
        Args:
            source_paths: Caminhos dos arquivos de origem
            content_id: ID do conteúdo (usado para criar subdiretório)
        
        Returns:
            List[str]: Caminhos locais dos arquivos salvos (URI file://)
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_content_id = self._sanitize_filename(content_id)
        
        content_dir = os.path.join(self.base_dir, f"{timestamp}_{safe_content_id}")
        os.makedirs(content_dir, exist_ok=True)
        
        saved_paths = []
        
        for i, source_path in enumerate(source_paths):
            if not os.path.exists(source_path):
                print(f"⚠️  Arquivo não encontrado: {source_path}")
                continue
            
            filename = f"slide_{i+1}.png"
            dest_path = os.path.join(content_dir, filename)
            
            shutil.copy2(source_path, dest_path)
            
            uri = f"file://{os.path.abspath(dest_path)}"
            saved_paths.append(uri)
        
        print(f"💾 Salvos {len(saved_paths)} arquivos em: {content_dir}")
        
        return saved_paths
    
    def _sanitize_filename(self, filename: str) -> str:
        """Remove caracteres inválidos para nomes de arquivo"""
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        return filename[:100]


class S3Storage(Storage):
    """
    Armazenamento em S3 com URLs presignadas
    
    NOTA: Implementação futura para integração com Instagram Graph API
    """
    
    def __init__(self, bucket_name: str, region: str = "us-east-1"):
        raise NotImplementedError(
            "S3Storage será implementado na próxima fase.\n"
            "Para usar com Instagram Graph API, você precisará:\n"
            "1. Configurar credenciais AWS (boto3)\n"
            "2. Fazer upload das imagens para bucket S3\n"
            "3. Gerar URLs presignadas válidas por 24h\n"
            "4. Retornar essas URLs para o InstagramPublisher"
        )
    
    def save(self, source_paths: List[str], content_id: str) -> List[str]:
        """Placeholder - será implementado"""
        return []
