# 🎬 Chatbot de Filmes com Memória – LangChain + LangGraph + Streamlit

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Latest-FF4B4B?style=flat-square&logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green?style=flat-square)
![LangGraph](https://img.shields.io/badge/LangGraph-Stateful-blueviolet?style=flat-square)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=flat-square&logo=openai)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

---

## 📚 Contexto Acadêmico

Este projeto foi desenvolvido como parte da **Formação em Inteligência Artificial**, oferecida pelo **Instituto ECOA PUC-Rio** em parceria com o **Serratec**.

A aplicação integra o **Módulo 3 – Introdução a Large Language Models (LLMs)**, com foco em:

- Engenharia de prompts
- Orquestração de LLMs
- Gerenciamento de estado conversacional
- Desenvolvimento de aplicações interativas com IA

> ⚠️ Apesar de ser um projeto acadêmico, foi desenvolvido com **boas práticas de engenharia de software**, visando simular um cenário real de produção.

---

## 🧠 Resumo Executivo

Este projeto consiste na construção de um **chatbot inteligente com memória**, capaz de:

- Manter o contexto da conversa ao longo do tempo
- Gerar respostas coerentes e contextualizadas
- Operar com interface web interativa
- Utilizar arquitetura baseada em **grafo de estados (LangGraph)**

A aplicação demonstra a implementação completa de um fluxo moderno de IA conversacional, integrando:

- **LLMs (OpenAI / OpenRouter)**
- **LangChain (prompt + abstrações)**
- **LangGraph (memória e fluxo de estados)**
- **Streamlit (interface web)**

---

## 🎯 Objetivos do Projeto

- Implementar um chatbot com **memória conversacional**
- Utilizar **LangGraph para controle de fluxo e estado**
- Construir uma interface interativa com **Streamlit**
- Aplicar boas práticas de:
  - organização de código
  - gerenciamento de estado
  - segurança (variáveis de ambiente)
  - experiência do usuário (UX)

---

## ⚙️ Funcionalidades

### 💬 Chat Inteligente com Memória

- Mantém histórico completo da conversa
- Responde com base no contexto anterior

### 🧠 Orquestração com LangGraph

- Fluxo baseado em estados
- Controle estruturado da conversa

### 🎭 Personalidade do Assistente

- Tom amigável e interativo
- Respostas naturais e fluídas

### 🌐 Interface Web (Streamlit)

- Exibição de mensagens em formato de chat
- Input dinâmico do usuário
- Atualização em tempo real

---

## 🛠️ Stack Tecnológico

| Categoria              | Tecnologia          | Função                       |
| ---------------------- | ------------------- | ---------------------------- |
| Linguagem              | Python              | Base da aplicação            |
| Interface              | Streamlit           | Frontend do chatbot          |
| Orquestração de IA     | LangChain           | Prompts e integração com LLM |
| Gerenciamento de fluxo | LangGraph           | Memória e estado da conversa |
| Modelo de IA           | OpenAI / OpenRouter | Geração de respostas         |
| Configuração           | python-dotenv       | Variáveis de ambiente        |

---

## 🎥 Demonstração da Aplicação

### 🏠 Interface inicial

![Interface do Chatbot](./assets/chatbot-home.png)

### 💬 Resposta com contexto e memória

![Resposta do Chatbot](./assets/chatbot-response.png)

---

## 🚀 Como Executar

### Pré-requisitos

- Python 3.13+
- pip ou conda
- Chave de API OpenAI (ou endpoint OpenRouter configurado)

### 1. Clonar e configurar ambiente

```bash
# Clone o repositório
git clone https://github.com/Diogooliveira10/movie-chatbot-memory-langgraph
cd movie-chatbot-memory-langgraph

# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Ativar ambiente (macOS/Linux)
source .venv/bin/activate
```

### 2. Instalar dependências

```bash
pip install -U langchain langchain-openai langgraph streamlit python-dotenv
```

### 3. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```bash
OPENAI_API_KEY=sk-...
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1  # (opcional, se usar OpenRouter)
```

### 4. Executar a aplicação

```bash
# Com módulo
python -m streamlit run main.py

# Ou diretamente
streamlit run main.py
```

A aplicação abrirá em `http://localhost:8501`

---

## 📁 Estrutura do Projeto

```
.
├── assets
├── interface.py        # Interface Streamlit
├── chatbot.py          # Lógica do chatbot + LangGraph
├── .env                # Variáveis de ambiente (não versionar)
├── .gitignore
└── README.md
Python
```

---

> Projeto desenvolvido durante atividade prática do curso **Formação em IA** do Instituto **ECOA PUC-Rio** em parceria com o **Serratec**.
