# 2.01 — Configurando o ambiente de desenvolvimento

Antes de escrever qualquer código com LangChain, vamos preparar um ambiente Python isolado para o projeto.
Ao final desta aula você terá:

- um **ambiente virtual** (`venv`) só deste projeto;
- as **bibliotecas** do curso instaladas;
- um arquivo **`requirements.txt`** para recriar o ambiente em qualquer máquina.

> **Pré-requisito:** Python 3 instalado. Confira com `python3 --version`.

---

## 1. Criar o ambiente virtual

**Por quê?** Sem um ambiente virtual, as bibliotecas são instaladas no Python do sistema e se misturam com
as de outros projetos. Com o `venv`, cada projeto tem as suas, nas versões que ele precisa.

Na raiz do projeto, rode:

```bash
python3 -m venv venv
```

- `python3 -m venv`: executa o módulo `venv`, que vem embutido no Python;
- o último `venv`: nome da pasta que será criada com o ambiente.

> A pasta `venv/` **não vai para o Git** (já está no `.gitignore`). Quem clonar o projeto cria a própria.

---

## 2. Ativar o ambiente

```bash
source venv/bin/activate
```

Funcionou se o terminal passar a mostrar `(venv)` no início da linha:

```text
(venv) usuario@maquina:~/langchain$
```

A partir daqui, `python` e `pip` apontam para o ambiente do projeto.

| Ação                | Comando                    |
|---------------------|----------------------------|
| Ativar (Linux/macOS) | `source venv/bin/activate` |
| Ativar (Windows)     | `venv\Scripts\activate`    |
| Desativar            | `deactivate`               |

> **Dica:** ative o ambiente sempre que abrir um terminal novo para trabalhar no projeto.

---

## 3. Instalar as bibliotecas

Com o ambiente ativo:

```bash
pip install langchain langchain-openai langchain-google-genai python-dotenv beautifulsoup4 pypdf
```

O que cada uma faz:

| Biblioteca               | Para que serve                                                        |
|--------------------------|-----------------------------------------------------------------------|
| `langchain`              | Núcleo do framework: prompts, chains, agentes etc.                    |
| `langchain-openai`       | Integração com os modelos da OpenAI (GPT).                            |
| `langchain-google-genai` | Integração com os modelos do Google (Gemini).                         |
| `python-dotenv`          | Carrega variáveis do arquivo `.env`, como as chaves de API.           |
| `beautifulsoup4`         | Extrai texto de páginas HTML, para usar sites como fonte de dados.    |
| `pypdf`                  | Lê arquivos PDF, para usar documentos como fonte de dados.            |

---

## 4. Gerar o `requirements.txt`

```bash
pip freeze > requirements.txt
```

- `pip freeze` lista **todas** as bibliotecas instaladas no ambiente, com a versão exata
  (inclusive as dependências que vieram junto);
- `>` grava essa lista no arquivo `requirements.txt`.

Esse arquivo **vai para o Git**: é a "receita" do ambiente.

> Instalou uma biblioteca nova? Rode `pip freeze > requirements.txt` de novo para atualizar a receita.

---

## Recriando o ambiente em outra máquina

Quem clonar o repositório não precisa repetir o passo 3. Basta:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

O `-r` diz ao `pip` para instalar tudo o que estiver listado no arquivo, nas mesmas versões.

---

## Resumo

```bash
python3 -m venv venv                 # 1. cria o ambiente
source venv/bin/activate             # 2. ativa
pip install langchain langchain-openai langchain-google-genai \
            python-dotenv beautifulsoup4 pypdf   # 3. instala
pip freeze > requirements.txt        # 4. salva a receita
```
