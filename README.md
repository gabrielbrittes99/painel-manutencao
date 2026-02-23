# 🚛 Kanban de Manutenção - Transportadora Gritsch

Este repositório contém os painéis para a gestão visual e ágil da frota em manutenção e controle de orçamentos.

Existem duas versões principais criadas nesse projeto:

---

## 1. Kanban de Orçamentos com Backend (Recomendado)

O painel de **Orçamentos** (`kanban_orcamentos.html`) agora é alimentado por um **Backend Real** desenvolvido em **Python (Django)**. Diferente do painel anterior, aqui as alterações não se perdem ao apagar o histórico do navegador e podem ser acessadas de forma centralizada.

### 🚀 Como Rodar o Servidor
Para que esse Kanban funcione, o servidor precisa estar ligado. Como você está usando o Linux (WSL), o ideal é usar um ambiente virtual:

1. Abra o seu terminal no WSL (`~/projetos/painel-manutencao`).
2. Crie e ative um ambiente virtual Python:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   # Se estiver usando o terminal fish como shell, o comando de ativar é:
   # source .venv/bin/activate.fish
   ```
3. Instale o Django (as dependências do projeto):
   ```bash
   pip install -r requirements.txt
   ```
4. Rode o comando para iniciar o backend e a API:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```
5. Mantenha o terminal aberto.
6. Acesse no seu navegador: **[http://localhost:8000](http://localhost:8000)**

> **💡 Dica:** Todos os orçamentos, alterações de colunas (drag & drop) e dados financeiros são salvos no arquivo físico `db.sqlite3` em tempo real.

---

## 2. Kanban de Manutenção Antigo (Apenas Frontend)

Este é o nosso quadro base focado em manutenção corretiva/acompanhamento. Ele roda apenas no navegador, sem uso de banco de dados (usa o *Local Storage* da máquina local).

### 🚀 Como Usar
1. Localize o arquivo `kanban_gritsch.html` na pasta do projeto.
2. Dê um duplo clique para abrir diretamente no seu navegador. (*Não é necessário rodar servidores*)

---

## � Resumo das Tecnologias Utilizadas

- **Frontend**: HTML5, JavaScript Vanilla e TailwindCSS (estilização rápida e responsiva).
- **Backend (Orçamentos)**: Python e Django framework, fornecendo as APIs JSON (`views.py`).
- **Banco de Dados (Orçamentos)**: SQLite embutido (arquivo `db.sqlite3`).
- **Bibliotecas Extras**: SortableJS (para o recurso de Arrastar e Soltar os cartões) e Lucide (Ícones).
# painel-manutencao
