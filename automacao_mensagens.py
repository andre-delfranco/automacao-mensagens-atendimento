"""
Automação de Mensagens de Atendimento
---------------------------------------
Pega uma lista de clientes/chamados (Excel ou CSV) e gera automaticamente
uma mensagem personalizada para cada um, escolhendo o modelo certo de
acordo com o status do atendimento (em andamento, concluído, atrasado, etc.).

Isso resolve um problema comum em atendimento ao cliente: escrever a mesma
mensagem, só trocando nome/prazo/protocolo, dezenas de vezes por dia.

Como usar (linha de comando):
    python automacao_mensagens.py chamados.xlsx mensagens_geradas.txt
    python automacao_mensagens.py chamados.csv mensagens_geradas.txt

A planilha de entrada precisa ter (pelo menos) estas colunas:
    Nome, Protocolo, Status, Prazo

O "Status" precisa ser um dos valores configurados em MODELOS_POR_STATUS
(veja abaixo) — mas é fácil adicionar novos status e modelos.
"""

import sys
import os
import pandas as pd


# Modelos de mensagem por status. Adicione ou edite à vontade.
MODELOS_POR_STATUS = {
    "em andamento": (
        "Olá {nome}, tudo bem? Seu chamado (protocolo {protocolo}) está em andamento "
        "e a previsão de retorno é até {prazo}. Assim que houver novidade, "
        "entraremos em contato. Qualquer dúvida, estou à disposição!"
    ),
    "concluído": (
        "Olá {nome}, tudo bem? Seu chamado (protocolo {protocolo}) foi concluído "
        "com sucesso em {prazo}. Fico à disposição caso precise de algo mais!"
    ),
    "atrasado": (
        "Olá {nome}, tudo bem? Peço desculpas pelo atraso no seu chamado "
        "(protocolo {protocolo}). Já estamos priorizando o atendimento e a nova "
        "previsão de conclusão é {prazo}. Agradeço a paciência!"
    ),
    "aguardando cliente": (
        "Olá {nome}, tudo bem? Seu chamado (protocolo {protocolo}) está aguardando "
        "uma informação sua para que possamos avançar até {prazo}. Poderia nos "
        "retornar assim que possível?"
    ),
}

MODELO_PADRAO = (
    "Olá {nome}, tudo bem? Segue atualização do seu chamado (protocolo {protocolo}): "
    "status atual é '{status}', com previsão para {prazo}."
)


def carregar_planilha(caminho_entrada: str) -> pd.DataFrame:
    """Lê a planilha de entrada, detectando se é Excel ou CSV pela extensão."""
    extensao = os.path.splitext(caminho_entrada)[1].lower()

    if extensao in (".xlsx", ".xls"):
        return pd.read_excel(caminho_entrada)
    elif extensao == ".csv":
        return pd.read_csv(caminho_entrada)
    else:
        raise ValueError(f"Formato '{extensao}' não suportado. Use .xlsx, .xls ou .csv.")


def gerar_mensagem(linha: pd.Series) -> str:
    """Escolhe o modelo certo com base no status e preenche os dados da linha."""
    status = str(linha.get("Status", "")).strip().lower()
    modelo = MODELOS_POR_STATUS.get(status, MODELO_PADRAO)

    return modelo.format(
        nome=linha.get("Nome", ""),
        protocolo=linha.get("Protocolo", ""),
        prazo=linha.get("Prazo", ""),
        status=linha.get("Status", ""),
    )


def gerar_mensagens(caminho_entrada: str, caminho_saida: str = None) -> str:
    """Lê a planilha inteira e gera um arquivo de texto com uma mensagem por cliente."""
    df = carregar_planilha(caminho_entrada)

    colunas_necessarias = {"Nome", "Protocolo", "Status", "Prazo"}
    colunas_faltando = colunas_necessarias - set(df.columns)
    if colunas_faltando:
        raise ValueError(
            f"Faltam colunas na planilha: {', '.join(colunas_faltando)}. "
            f"Colunas esperadas: {', '.join(colunas_necessarias)}."
        )

    mensagens = []
    for _, linha in df.iterrows():
        mensagem = gerar_mensagem(linha)
        mensagens.append(f"Para: {linha['Nome']}\n{mensagem}\n{'-' * 60}")

    texto_final = "\n\n".join(mensagens)

    if caminho_saida is None:
        nome_base = os.path.splitext(caminho_entrada)[0]
        caminho_saida = f"{nome_base}_mensagens.txt"

    with open(caminho_saida, "w", encoding="utf-8") as arquivo:
        arquivo.write(texto_final)

    return caminho_saida


def main():
    if len(sys.argv) < 2:
        print("Uso: python automacao_mensagens.py chamados.xlsx [mensagens_geradas.txt]")
        sys.exit(1)

    caminho_entrada = sys.argv[1]
    caminho_saida = sys.argv[2] if len(sys.argv) > 2 else None

    resultado = gerar_mensagens(caminho_entrada, caminho_saida)
    print(f"Mensagens geradas com sucesso! Arquivo salvo em: {resultado}")


if __name__ == "__main__":
    main()
