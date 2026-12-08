"""
IA de Busca na Web — Responde perguntas do usuário e busca automaticamente na internet
Baseado em: LangChain + NestDaddy (busca na web + leitura de páginas)

Instalação:
    pip install -r requirements.txt

Configuração (variáveis de ambiente — o programa NÃO sobrescreve nenhuma):
    export NESTDADDY_API_KEY="sua-chave"
    export OPENAI_API_KEY="sua-chave-openai"

Uso:
    python3 ia_busca_web.py
"""

import os
import sys

from langchain.agents import create_agent
from langchain_nestdaddy import NestDaddySearch, NestDaddyNewsSearch, NestDaddyReadPage

CHAVES_NECESSARIAS = ("NESTDADDY_API_KEY", "OPENAI_API_KEY")


def verificar_chaves() -> list[str]:
    """Retorna as chaves de API que estão faltando no ambiente."""
    return [nome for nome in CHAVES_NECESSARIAS if not os.environ.get(nome)]


def criar_agente():
    """Cria o agente sob demanda (importar o módulo não cria nada nem exige chave)."""
    return create_agent(
        "openai:gpt-4o-mini",  # ou "anthropic:claude-sonnet-4-5", etc.
        tools=[
            NestDaddySearch(max_results=5),      # Busca geral na web
            NestDaddyNewsSearch(days=7),          # Notícias dos últimos 7 dias
            NestDaddyReadPage(max_chars=8000),    # Ler conteúdo completo da página
        ],
        system_prompt=(
            "Você é um assistente de pesquisa. Regras:\n"
            "1. Se a pergunta envolver informações atuais, eventos recentes, dados ou fatos, "
            "   primeiro use a ferramenta de busca para encontrar fontes.\n"
            "2. Se os resultados da busca não forem claros o suficiente, use a ferramenta de leitura "
            "   de páginas para ler o conteúdo completo dos links principais.\n"
            "3. Ao responder, cite as fontes (URL ou nome do site).\n"
            "4. Se não encontrar informação confiável, diga isso claramente, não invente."
        ),
    )


def extrair_texto(conteudo) -> str:
    """Extrai o texto da última mensagem, que pode vir como string ou
    como lista de blocos (formato das versões novas do LangChain)."""
    if isinstance(conteudo, str):
        return conteudo
    if isinstance(conteudo, list):
        partes = []
        for bloco in conteudo:
            if isinstance(bloco, dict):
                partes.append(bloco.get("text", ""))
            else:
                partes.append(str(bloco))
        return "".join(partes)
    return str(conteudo)


def conversar():
    faltando = verificar_chaves()
    if faltando:
        print("⚠️  Chaves de API faltando: " + ", ".join(faltando))
        print("Defina as variáveis de ambiente antes de rodar, por exemplo:")
        for nome in faltando:
            print(f'    export {nome}="sua-chave"')
        print("O programa lê as chaves do ambiente — ele não usa valores fixos no código.")
        return

    agent = criar_agente()

    print("=" * 55)
    print("  🌐 IA de Busca na Web (digite 'sair' para encerrar)")
    print("=" * 55)

    while True:
        pergunta = input("\n👤 Você: ").strip()
        if pergunta.lower() in ("sair", "exit", "quit"):
            print("👋 Até mais!")
            break
        if not pergunta:
            continue

        print("\n🤖 Pensando e buscando na web...\n")

        try:
            resultado = agent.invoke({
                "messages": [{"role": "user", "content": pergunta}]
            })
            resposta = extrair_texto(resultado["messages"][-1].content)
            print(f"🤖 IA: {resposta}")
        except Exception as e:
            print(f"⚠️ Erro: {e}")
            print("Verifique se as chaves de API estão corretas e se há rede disponível.")


if __name__ == "__main__":
    sys.exit(conversar())
