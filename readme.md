# Chatbot por Terminal (Groq API)

Descrição
- Projeto simples de chatbot por terminal que se comunica com a Groq API para gerar respostas. O script principal é `main.py` e roda no terminal/PowerShell.

Funcionalidades
- Conversa interativa no terminal
- Envio de prompts para a API da Groq
- Leitura de variáveis sensíveis a partir de um arquivo `.env`

Requisitos
- Python 3.8+
- Conexão com a internet

Instalação e ambiente virtual (Windows - PowerShell)
1. Criar o ambiente virtual:

```powershell
python -m venv .venv
```

2. Ativar o ambiente virtual (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Instalar dependências (se houver um `requirements.txt`):

```powershell
pip install -r requirements.txt
# ou instale pacotes usados, por exemplo:
pip install requests python-dotenv
```

Configurar variáveis de ambiente (`.env`)
- Crie um arquivo `.env` na raiz do projeto com as credenciais necessárias para acessar a Groq API. Exemplo mínimo:

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_API_BASE_URL=https://api.your-groq-endpoint.example
```

- Substitua os valores acima pelos fornecidos pela Groq. O `main.py` deve carregar essas variáveis usando `python-dotenv` ou `os.environ`.

Como executar
1. Ative o `venv` conforme instruído acima.
2. Execute o bot:

```powershell
python main.py
```

Uso
- Ao rodar, o script deverá abrir um prompt no terminal onde você digita mensagens e recebe respostas obtidas via Groq API.

Boas práticas
- Nunca comite o arquivo `.env` com chaves reais em repositórios públicos.
- Use variáveis de ambiente seguras em produção (secret manager, variáveis CI/CD, etc.).

Dúvidas e contribuições
- Se quiser, posso gerar um `requirements.txt` com as dependências detectadas ou atualizar o `main.py` para exemplificar o carregamento do `.env`.

---
Arquivo: [readme.md](readme.md)
