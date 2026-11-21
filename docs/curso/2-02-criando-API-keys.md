# 2.02 — Criando as API keys

Para usar os modelos do Google (Gemini) e da OpenAI (GPT) pelo código, precisamos de uma **API key** de cada um.
Ao final desta aula você terá:

- uma chave do **Google AI Studio**;
- uma chave da **OpenAI**;
- as duas guardadas com segurança num arquivo **`.env`**, fora do Git.

> **O que é uma API key?** É uma senha que identifica você ao chamar a API. Todo uso feito com ela é
> registrado e cobrado na sua conta. Por isso, **nunca a compartilhe nem a envie para o GitHub**.

---

## 1. Chave do Google (Gemini)

1. Acesse <https://aistudio.google.com/> e entre com sua conta Google.
2. No menu, clique em **Chaves de API** (*Get API key*).
3. Se ainda não tiver um projeto, crie um quando o site pedir.
4. Clique em **Criar chave de API** e **copie** a chave gerada.

---

## 2. Chave da OpenAI (GPT)

1. Acesse <https://platform.openai.com/> e entre na sua conta.
2. No menu, clique em **API keys**.
3. Clique em **Create new secret key**.
4. Na aba **You**, deixe o projeto como **Default Project** e confirme.
5. **Copie a chave na hora.** A OpenAI só mostra a chave completa uma vez; se perder, terá que criar outra.

> A API da OpenAI é paga à parte da assinatura do ChatGPT. Se as chamadas falharem por falta de
> saldo, confira a área de *Billing* da plataforma.

---

## 3. Guardar as chaves no `.env`

As chaves **não** devem ficar escritas no código. Elas vão para um arquivo `.env` na raiz do projeto,
que a biblioteca `python-dotenv` (instalada na aula anterior) carrega para o programa.

Crie o arquivo `.env` na raiz do projeto:

```dotenv
#OpenAI API Key
OPENAI_API_KEY=sk-...sua-chave-aqui

#Google API Key
GOOGLE_API_KEY=AIza...sua-chave-aqui
```

Cuidados com o formato:
- sem espaços em volta do `=`;
- sem aspas em volta da chave;
- os nomes `OPENAI_API_KEY` e `GOOGLE_API_KEY` são os que as integrações do LangChain procuram por padrão.

---

## 4. Criar o `.env.example`

O `.env` fica **fora do Git** (está no `.gitignore`). Mas quem clonar o projeto precisa saber quais variáveis
criar. Para isso existe o `.env.example`: o mesmo arquivo, com valores falsos, e esse **vai para o Git**.

```dotenv
#OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

#Google API Key
GOOGLE_API_KEY=your_google_api_key_here
```

Quem clonar o repositório só precisa copiar e preencher:

```bash
cp .env.example .env
```

| Arquivo        | Tem as chaves reais? | Vai para o Git? |
|----------------|----------------------|-----------------|
| `.env`         | Sim                  | **Não**         |
| `.env.example` | Não (valores falsos) | Sim             |

---

## 5. Conferir se as chaves estão sendo lidas

Com o ambiente virtual ativo, rode na raiz do projeto:

```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('OpenAI:', bool(os.getenv('OPENAI_API_KEY'))); print('Google:', bool(os.getenv('GOOGLE_API_KEY')))"
```

O esperado é:

```text
OpenAI: True
Google: True
```

Se aparecer `False`, confira se o `.env` está na raiz do projeto e se o nome da variável está escrito igual.

> **Vazou uma chave?** Revogue-a no painel (Google AI Studio ou OpenAI) e gere uma nova. Apagar o commit
> não basta: quem já viu a chave ainda pode usá-la.
