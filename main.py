#!/usr/bin/env python3
"""
Sistema Automatizado de Geração e Publicação de Carrosséis Filosóficos

Gera conteúdo filosófico estruturado usando Gemini AI e publica
carrosséis visuais no Instagram periodicamente.
"""

import os
import sys
import logging
import schedule
import time
import random
from datetime import datetime
from typing import Optional

import yaml

from src.factories.pipeline_factory import PipelineFactory
from src.models.content import PhilosophicalContent, PublicationResult


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('output/logs/app.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)


class PhilosophicalCarouselPipeline:
    """Pipeline completo de geração e publicação de carrosséis filosóficos"""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        self.config = self._load_config(config_path)
        self._initialize_components()
        self._create_output_dirs()
    
    def _load_config(self, config_path: str) -> dict:
        """Carrega configuração do arquivo YAML"""
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            logger.warning(f"Arquivo de configuração não encontrado: {config_path}")
            return self._default_config()
    
    def _default_config(self) -> dict:
        """Retorna configuração padrão"""
        return {
            'pipeline': {
                'generator': 'gemini',
                'validator': 'philosophical',
                'renderer': 'pillow',
                'publisher': 'mock',
                'storage': 'local'
            },
            'output': {
                'images_dir': 'output/images',
                'logs_dir': 'output/logs',
                'temp_dir': 'output/temp'
            },
            'topics': []
        }
    
    def _initialize_components(self):
        """Inicializa componentes do pipeline usando Factory Pattern"""
        pipeline_config = self.config['pipeline']
        
        self.generator = PipelineFactory.create_generator(pipeline_config['generator'])
        self.validator = PipelineFactory.create_validator(pipeline_config['validator'])
        self.renderer = PipelineFactory.create_renderer(pipeline_config['renderer'])
        self.publisher = PipelineFactory.create_publisher(pipeline_config['publisher'])
        self.storage = PipelineFactory.create_storage(
            pipeline_config['storage'],
            base_dir=self.config['output']['images_dir']
        )
        
        logger.info("✅ Componentes do pipeline inicializados")
    
    def _create_output_dirs(self):
        """Cria diretórios de saída se não existirem"""
        for dir_path in self.config['output'].values():
            os.makedirs(dir_path, exist_ok=True)
    
    def generate_and_publish(self, topic: Optional[str] = None) -> PublicationResult:
        """
        Executa pipeline completo: gera conteúdo, valida, renderiza e publica
        
        Args:
            topic: Tópico filosófico específico (opcional)
        
        Returns:
            PublicationResult com detalhes da publicação
        """
        logger.info("=" * 80)
        logger.info("🚀 Iniciando geração de carrossel filosófico")
        logger.info("=" * 80)
        
        try:
            if topic is None and self.config.get('topics'):
                topic = random.choice(self.config['topics'])
                logger.info(f"📚 Tópico selecionado: {topic}")
            
            logger.info("🤖 Gerando conteúdo com Gemini AI...")
            content = self.generator.generate(topic)
            logger.info(f"✅ Conteúdo gerado: {content.topic}")
            
            logger.info("🔍 Validando conteúdo...")
            is_valid, errors = self.validator.validate(content)
            
            if not is_valid:
                logger.error(f"❌ Validação falhou: {errors}")
                return PublicationResult(
                    success=False,
                    content_id=content.topic,
                    error_message=f"Validação falhou: {', '.join(errors)}"
                )
            
            logger.info("✅ Conteúdo validado com sucesso")
            
            logger.info("🎨 Renderizando slides visuais...")
            temp_dir = self.config['output']['temp_dir']
            image_paths = self.renderer.render(content, temp_dir)
            logger.info(f"✅ {len(image_paths)} slides renderizados")
            
            logger.info("💾 Salvando imagens no storage...")
            saved_paths = self.storage.save(image_paths, content.topic)
            logger.info(f"✅ {len(saved_paths)} arquivos salvos")
            
            logger.info("📤 Publicando no Instagram...")
            result = self.publisher.publish(content, image_paths)
            
            if result.success:
                logger.info("=" * 80)
                logger.info("🎉 PUBLICAÇÃO CONCLUÍDA COM SUCESSO!")
                logger.info(f"📝 Tópico: {content.topic}")
                logger.info(f"🖼️  Imagens: {len(image_paths)}")
                logger.info(f"🔗 URL: {result.instagram_post_url}")
                logger.info("=" * 80)
            else:
                logger.error(f"❌ Erro na publicação: {result.error_message}")
            
            return result
            
        except Exception as e:
            logger.exception(f"💥 Erro no pipeline: {e}")
            return PublicationResult(
                success=False,
                content_id="ERRO",
                error_message=str(e)
            )
    
    def run_scheduled(self):
        """Executa pipeline com agendamento periódico"""
        scheduling = self.config.get('scheduling', {})
        
        if not scheduling.get('enabled', False):
            logger.info("⚠️  Agendamento desabilitado. Execute manualmente com run_once()")
            return
        
        interval_hours = scheduling.get('interval_hours', 24)
        initial_delay = scheduling.get('initial_delay_seconds', 10)
        
        logger.info(f"⏰ Agendamento configurado: publicação a cada {interval_hours} horas")
        logger.info(f"⏳ Delay inicial: {initial_delay} segundos")
        
        schedule.every(interval_hours).hours.do(self.generate_and_publish)
        
        logger.info(f"⏳ Aguardando {initial_delay}s antes da primeira execução...")
        time.sleep(initial_delay)
        
        self.generate_and_publish()
        
        logger.info("🔄 Sistema em modo de agendamento. Pressione Ctrl+C para parar.")
        
        while True:
            schedule.run_pending()
            time.sleep(60)
    
    def run_once(self, topic: Optional[str] = None):
        """Executa pipeline uma única vez"""
        logger.info("🎯 Modo de execução única")
        return self.generate_and_publish(topic)


def main():
    """Função principal"""
    os.makedirs("output/logs", exist_ok=True)
    
    logger.info("=" * 80)
    logger.info("📱 Sistema de Carrosséis Filosóficos para Instagram")
    logger.info("=" * 80)
    
    try:
        pipeline = PhilosophicalCarouselPipeline()
        
        if len(sys.argv) > 1:
            if sys.argv[1] == "--once":
                topic = sys.argv[2] if len(sys.argv) > 2 else None
                pipeline.run_once(topic)
            elif sys.argv[1] == "--scheduled":
                pipeline.run_scheduled()
            else:
                logger.error(f"Argumento desconhecido: {sys.argv[1]}")
                print("\nUso:")
                print("  python main.py --once [tópico]     # Executa uma vez")
                print("  python main.py --scheduled         # Executa com agendamento")
        else:
            pipeline.run_once()
            
    except KeyboardInterrupt:
        logger.info("\n👋 Sistema interrompido pelo usuário")
    except Exception as e:
        logger.exception(f"💥 Erro fatal: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
