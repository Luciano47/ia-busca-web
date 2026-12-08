# 🌐 IA de Busca na Web

Agente de pesquisa em Python (LangChain + NestDaddy): você pergunta no terminal e ele busca na web, lê as páginas principais quando precisa e responde citando as fontes. Inclui busca geral, busca de notícias dos últimos 7 dias e leitura completa de páginas.

## Instalação e configuração

```bash
pip install -r requirements.txt
export NESTDADDY_API_KEY="sua-chave"
export OPENAI_API_KEY="sua-chave-openai"
python3 ia_busca_web.py
```

Digite `sair` para encerrar a conversa.

## Correções nesta versão

- **O programa apagava as chaves verdadeiras do usuário:** o código mandava definir as variáveis de ambiente, mas logo depois **sobrescrevia** as duas com os textos `"sua-chave-nestdaddy"` e `"sua-chave-openai"` — ou seja, mesmo com tudo configurado certo, o agente sempre falhava na autenticação. Agora ele só **lê** as chaves do ambiente e, se faltar alguma, avisa qual é e como definir, sem tocar nos valores
- **O agente era criado na importação do arquivo:** importar o módulo já exigia chave válida e montava tudo. Agora a criação fica na função `criar_agente()`, chamada só quando a conversa começa
- A resposta do agente pode vir como lista de blocos nas versões novas do LangChain — a extração do texto agora trata os dois formatos (string e blocos)
- Adicionado `requirements.txt` (langchain, langchain-nestdaddy, langchain-openai), que não existia

## Estrutura

- `ia_busca_web.py` — programa completo (`verificar_chaves`, `criar_agente`, `extrair_texto`, `conversar`)
- `requirements.txt` — dependências
