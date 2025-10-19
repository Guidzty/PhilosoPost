# Sistema de Carrosséis Filosóficos para Instagram

## Visão Geral
Sistema automatizado em Python que gera conteúdo filosófico educacional usando Gemini AI e publica carrosséis visuais no Instagram. Implementa padrão Factory para modularidade e escalabilidade.

## Arquitetura do Projeto

### Componentes Principais
1. **Generator (Gemini AI)**: Gera conteúdo filosófico estruturado via LLM
2. **Validator**: Valida citações, alt-text e filtra linguagem sensível
3. **Renderer (Pillow)**: Renderiza carrosséis visuais 1080×1350 px
4. **Publisher**: Publica no Instagram (mock para testes, real via Graph API)
5. **Storage**: Armazena imagens localmente (S3 planejado para futuro)

### Pipeline de Execução
```
Geração (Gemini) → Validação → Renderização (Pillow) → Armazenamento → Publicação (Instagram/Mock)
```

## Estrutura de Arquivos
```
src/
  models/          # Pydantic models (PhilosophicalContent, PublicationResult)
  generators/      # GeminiContentGenerator
  validators/      # PhilosophicalContentValidator
  renderers/       # PillowCarouselRenderer
  publishers/      # InstagramPublisher, MockPublisher
  storage/         # LocalStorage, S3Storage (futuro)
  factories/       # PipelineFactory (Factory Pattern)
config/
  config.yaml      # Configuração centralizada
output/
  images/          # Carrosséis gerados
  logs/            # Logs de publicação e erros
  temp/            # Arquivos temporários de renderização
```

## Configurações Importantes

### Variáveis de Ambiente Necessárias
- `GEMINI_API_KEY` (obrigatório) - Chave da API do Gemini
- `INSTAGRAM_ACCESS_TOKEN` (opcional) - Para publicação real
- `INSTAGRAM_ACCOUNT_ID` (opcional) - Para publicação real

### Configuração via config.yaml
- Pipeline: escolha de componentes (gemini, mock, pillow, local)
- Agendamento: intervalo de publicações automáticas
- Tópicos: lista de temas filosóficos
- Rendering: cores, dimensões, fontes

## Estado Atual (19/10/2025)

### Implementado
- ✅ Integração com Gemini AI para geração de conteúdo
- ✅ Validador completo com filtros de linguagem sensível
- ✅ Renderizador visual Pillow com tipografia hierárquica
- ✅ MockPublisher para testes locais
- ✅ LocalStorage para armazenamento de imagens
- ✅ Factory Pattern para modularidade
- ✅ Sistema de agendamento periódico com `schedule`
- ✅ Script principal com modos --once e --scheduled
- ✅ Logging estruturado em arquivo e console

### Pendente/Futuro
- ⏳ S3Storage para URLs públicas (necessário para Instagram Graph API)
- ⏳ InstagramPublisher funcional (requer S3Storage)
- ⏳ Dashboard web para revisão de conteúdo
- ⏳ Templates visuais customizáveis
- ⏳ Analytics e métricas de performance
- ⏳ Banco de dados para histórico

## Como Usar

### Execução Única (Teste)
```bash
python main.py --once
```

### Com Tópico Específico
```bash
python main.py --once "Existencialismo e liberdade"
```

### Modo Agendado
```bash
python main.py --scheduled
```

## Tecnologias Utilizadas
- **Python 3.11**: Linguagem principal
- **Gemini AI (google-genai)**: Geração de conteúdo via LLM
- **Pillow (PIL)**: Renderização de imagens
- **Pydantic**: Validação de dados e modelos
- **PyYAML**: Configuração
- **schedule**: Agendamento de tarefas
- **requests**: HTTP client para Instagram Graph API

## Decisões Arquiteturais

### Factory Pattern
Permite trocar implementações sem alterar o pipeline:
```python
generator = PipelineFactory.create_generator("gemini")
publisher = PipelineFactory.create_publisher("mock")  # ou "instagram"
```

### Modelos Pydantic
Garantem validação de tipos e estrutura de dados em runtime.

### Validação Multi-Camadas
1. Pydantic: validação de schema
2. PhilosophicalContentValidator: regras de negócio
3. Gemini AI: geração seguindo instruções estruturadas

## Limitações Atuais

### Instagram Graph API
- Requer URLs públicas para imagens (S3/Cloud Storage)
- LocalStorage não é compatível com Graph API
- MockPublisher usado para desenvolvimento

### Fontes
- Usa DejaVu Sans (padrão Linux)
- Fallback para fonte default se não encontrar TrueType

## Próximas Etapas Técnicas
1. Implementar S3Storage com boto3
2. Integrar S3Storage no InstagramPublisher
3. Adicionar retry logic para chamadas API
4. Implementar cache de conteúdo gerado
5. Adicionar testes unitários

## Observações de Desenvolvimento
- Todos os módulos seguem interface abstrata
- Type hints completos em todo o código
- Logging estruturado para debugging
- Configuração centralizada facilita ajustes
- Sistema pronto para expansão modular
