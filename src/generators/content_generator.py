import json
import os
from abc import ABC, abstractmethod
from typing import Optional
from google import genai
from google.genai import types
from pydantic import BaseModel

from src.models.content import PhilosophicalContent


class ContentGenerator(ABC):
    """Interface abstrata para geradores de conteúdo"""
    
    @abstractmethod
    def generate(self, topic: Optional[str] = None) -> PhilosophicalContent:
        """Gera conteúdo filosófico estruturado"""
        pass


class GeminiContentGenerator(ContentGenerator):
    """Gerador de conteúdo usando Gemini AI"""
    
    def __init__(self):
        api_key = os.environ.get("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY não encontrada nas variáveis de ambiente")
        
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.0-flash-exp"
    
    def generate(self, topic: Optional[str] = None) -> PhilosophicalContent:
        """
        Gera conteúdo filosófico completo via Gemini AI
        
        Args:
            topic: Tópico filosófico específico (opcional, Gemini escolhe se None)
        
        Returns:
            PhilosophicalContent com todos os campos preenchidos
        """
        
        system_prompt = """Você é um especialista em filosofia que cria conteúdo educacional para Instagram.

Gere conteúdo filosófico estruturado seguindo EXATAMENTE este formato JSON:

{
  "hook": "Frase de impacto que desperta curiosidade (max 100 caracteres)",
  "definition": "Definição clara e acessível do conceito filosófico (max 200 caracteres)",
  "example": "Exemplo prático, metáfora ou analogia ilustrativa (max 200 caracteres)",
  "application": "Como aplicar este conceito no dia a dia (max 200 caracteres)",
  "quote": "Citação filosófica relevante (MÁXIMO 25 PALAVRAS)",
  "quote_author": "Nome do Autor, Obra/Livro",
  "caption": "Legenda engajadora para Instagram (max 300 caracteres)",
  "hashtags": ["filosofia", "reflexao", "pensamento", "mais 7 hashtags relevantes"],
  "alt_texts": [
    "Slide 1: [descrição do hook]",
    "Slide 2: [descrição da definição]",
    "Slide 3: [descrição do exemplo]",
    "Slide 4: [descrição da aplicação]",
    "Slide 5: [descrição da citação e autor]"
  ],
  "topic": "Área/Conceito filosófico abordado"
}

REGRAS IMPORTANTES:
1. A citação DEVE ter no máximo 25 palavras
2. A citação DEVE incluir autor e obra
3. Use linguagem acessível, evite jargões
4. Evite temas políticos, religiosos ou polêmicos
5. Foque em filosofia prática aplicável ao cotidiano
6. Gere SEMPRE 10 hashtags relevantes
7. Os alt_texts devem descrever o conteúdo visual de cada slide
8. Mantenha os textos concisos para caber nos slides

Retorne APENAS o JSON válido, sem comentários ou texto adicional."""

        user_prompt = f"Gere conteúdo filosófico sobre: {topic}" if topic else \
                     "Gere conteúdo filosófico sobre um tópico interessante e relevante"
        
        response = None
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[
                    types.Content(role="user", parts=[types.Part(text=user_prompt)])
                ],
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    response_mime_type="application/json",
                    temperature=0.9,
                    max_output_tokens=2048
                )
            )
            
            if not response.text:
                raise ValueError("Resposta vazia do Gemini")
            
            data = json.loads(response.text)
            
            if isinstance(data, list):
                if len(data) > 0:
                    data = data[0]
                else:
                    raise ValueError("Gemini retornou lista vazia")
            
            if not isinstance(data, dict):
                raise ValueError(f"Gemini retornou tipo inesperado: {type(data)}")
            
            return PhilosophicalContent(**data)
            
        except json.JSONDecodeError as e:
            response_text = response.text if response else "N/A"
            raise ValueError(f"Erro ao parsear JSON do Gemini: {e}\nResposta: {response_text}")
        except Exception as e:
            raise RuntimeError(f"Erro ao gerar conteúdo com Gemini: {e}")
