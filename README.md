# 📱 Sistema Automatizado de Carrosséis Filosóficos para Instagram

Sistema completo em Python que gera conteúdo filosófico educacional usando Gemini AI e publica carrosséis visuais no Instagram de forma automatizada.

## 🌟 Principais Funcionalidades

### 1. Geração de Conteúdo Filosófico
- Gera slides estruturados seguindo formato: **Hook → Definição → Exemplo → Aplicação → Citação**
- Usa Gemini AI para criar conteúdo original e relevante
- Produz legenda, hashtags e alt-text automaticamente

### 2. Validação e Curadoria
- Verifica citações com máximo 25 palavras e referência ao autor
- Garante alt-text em todos os 5 slides do carrossel
- Filtra linguagem sensível (política, religião, ofensas)
- Valida campos obrigatórios e estrutura de dados

### 3. Renderização Visual
- Gera carrosséis 1080×1350 px (formato Instagram) usando Pillow
- Design profissional com tipografia hierárquica
- Paleta de cores personalizável
- Slides visuais otimizados para engajamento

### 4. Publicação Automática
- **MockPublisher**: Simula publicação para testes locais
- **InstagramPublisher**: Publica via Instagram Graph API (necessita configuração adicional)
- Salva logs detalhados de cada publicação

### 5. Armazenamento Modular
- **LocalStorage**: Mantém arquivos localmente (URI file://)
- **S3Storage**: (Planejado) Armazenamento em nuvem com URLs presignadas

### 6. Orquestração via Factory Pattern
- Componentes modulares facilmente substituíveis
- Generator, Validator, Renderer, Publisher, Storage
- Configuração centralizada via YAML

## 🚀 Como Usar

### Requisitos
- Python 3.11+
- GEMINI_API_KEY (obrigatório)
- INSTAGRAM_ACCESS_TOKEN e INSTAGRAM_ACCOUNT_ID (para publicação real)

### Configuração Inicial

1. Configure sua API key do Gemini:
```bash
export GEMINI_API_KEY="sua-chave-aqui"
```

2. Ajuste configurações no arquivo `config/config.yaml`

### Execução

**Execução única (teste):**
```bash
python main.py --once
```

**Com tópico específico:**
```bash
python main.py --once "Existencialismo e liberdade"
```

**Modo agendado (periódico):**
```bash
python main.py --scheduled
```

## 📁 Estrutura do Projeto

```
├── src/
│   ├── models/           # Modelos de dados (Pydantic)
│   ├── generators/       # Geradores de conteúdo (Gemini AI)
│   ├── validators/       # Validadores de conteúdo
│   ├── renderers/        # Renderizadores visuais (Pillow)
│   ├── publishers/       # Publishers (Instagram, Mock)
│   ├── storage/          # Armazenamento (Local, S3)
│   └── factories/        # Factory Pattern
├── config/
│   └── config.yaml       # Configuração central
├── output/
│   ├── images/           # Imagens geradas
│   ├── logs/             # Logs de publicação
│   └── temp/             # Arquivos temporários
├── main.py               # Script principal
└── README.md
```

## ⚙️ Configuração

Edite `config/config.yaml` para ajustar:
- Tipo de publisher (mock ou instagram)
- Intervalos de agendamento
- Tópicos filosóficos
- Cores e dimensões dos slides
- Diretórios de saída

## 🔄 Pipeline de Execução

1. **Geração**: Gemini AI cria conteúdo estruturado
2. **Validação**: Verifica qualidade e conformidade
3. **Renderização**: Cria slides visuais 1080×1350 px
4. **Armazenamento**: Salva arquivos localmente
5. **Publicação**: Publica no Instagram (ou simula)
6. **Log**: Registra resultado da operação

## 📊 Saídas

### Imagens Geradas
Salvas em `output/images/TIMESTAMP_TOPICO/`:
- `slide_1.png` - Hook
- `slide_2.png` - Definição
- `slide_3.png` - Exemplo
- `slide_4.png` - Aplicação
- `slide_5.png` - Citação

### Logs de Publicação
Salvos em `output/logs/publication_TIMESTAMP.json`:
```json
{
  "timestamp": "2025-10-19T10:30:00",
  "topic": "Existencialismo",
  "caption": "Reflexões sobre liberdade e escolha...",
  "hashtags": ["#filosofia", "#existencialismo", ...],
  "image_paths": [...],
  "status": "MOCK_PUBLISHED"
}
```

## 🎨 Customização

### Personalizar Cores e Estilo
Edite `src/renderers/carousel_renderer.py`:
```python
BACKGROUND_COLOR = (20, 20, 30)    # Fundo escuro
TEXT_COLOR = (255, 255, 255)       # Texto branco
ACCENT_COLOR = (100, 150, 255)     # Destaques azul
```

### Adicionar Novos Tópicos
Edite `config/config.yaml`:
```yaml
topics:
  - "Ética e virtude"
  - "Filosofia da mente"
  - "Seu novo tópico aqui"
```

### Trocar Publisher
Em `config/config.yaml`:
```yaml
pipeline:
  publisher: "mock"  # ou "instagram" para publicação real
```

## 🔐 Publicação Real no Instagram

Para usar o InstagramPublisher:

1. Configure credenciais:
```bash
export INSTAGRAM_ACCESS_TOKEN="seu-token"
export INSTAGRAM_ACCOUNT_ID="seu-id"
```

2. **IMPORTANTE**: Você precisa configurar armazenamento S3 ou similar para hospedar as imagens com URLs públicas acessíveis pela API do Instagram.

3. Atualize `config/config.yaml`:
```yaml
pipeline:
  publisher: "instagram"
  storage: "s3"  # quando implementado
```

## 📋 Próximos Passos

- [ ] Implementar S3Storage para URLs públicas
- [ ] Adicionar dashboard web de revisão
- [ ] Criar templates visuais customizáveis
- [ ] Integrar analytics de performance
- [ ] Implementar banco de dados para histórico

## 🤝 Contribuindo

Este é um sistema modular. Para adicionar novos componentes:

1. Crie sua implementação herdando da interface abstrata
2. Registre no Factory correspondente
3. Configure em `config.yaml`

## 📝 Licença

Projeto desenvolvido para automação de conteúdo educacional filosófico.
