"""Análise de funil de prospecção por canal (dados fictícios).

Como rodar (a partir da pasta do projeto):
    python src/analise_funil.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # salva os gráficos em arquivo, sem abrir janela
import matplotlib.pyplot as plt
import pandas as pd

PASTA_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_DADOS = PASTA_PROJETO / "data" / "funil_prospeccao.csv"
PASTA_DOCS = PASTA_PROJETO / "docs"

ETAPAS = ["contatos", "respostas", "reunioes_agendadas", "reunioes_realizadas"]
NOMES_ETAPAS = ["Contatos", "Respostas", "Reuniões agendadas", "Reuniões realizadas"]


def carregar_dados(caminho=ARQUIVO_DADOS):
    """Lê o CSV do funil e converte a coluna de semana para data."""
    return pd.read_csv(caminho, parse_dates=["semana"])


def taxa(parte, total):
    """Calcula uma taxa em porcentagem, evitando divisão por zero."""
    if total == 0:
        return 0.0
    return round(100 * parte / total, 1)


def calcular_taxas(totais):
    """Recebe os totais de cada etapa e devolve as taxas de conversão e o show rate."""
    return {
        "taxa_resposta": taxa(totais["respostas"], totais["contatos"]),
        "resposta_para_agendada": taxa(totais["reunioes_agendadas"], totais["respostas"]),
        "agendada_para_realizada": taxa(totais["reunioes_realizadas"], totais["reunioes_agendadas"]),
        "contato_para_realizada": taxa(totais["reunioes_realizadas"], totais["contatos"]),
    }


def resumo_geral(df):
    """Soma todas as etapas do funil."""
    return df[ETAPAS].sum()


def resumo_por_canal(df):
    """Agrupa o funil por canal e calcula as taxas de cada um."""
    por_canal = df.groupby("canal")[ETAPAS].sum()
    por_canal["taxa_resposta"] = [taxa(r.respostas, r.contatos) for r in por_canal.itertuples()]
    por_canal["resposta_para_agendada"] = [taxa(r.reunioes_agendadas, r.respostas) for r in por_canal.itertuples()]
    # Show rate: das reuniões agendadas, quantas realmente aconteceram
    por_canal["show_rate"] = [taxa(r.reunioes_realizadas, r.reunioes_agendadas) for r in por_canal.itertuples()]
    return por_canal.sort_values("show_rate", ascending=False)


def grafico_funil_geral(totais, caminho):
    """Funil horizontal com o total de cada etapa."""
    valores = [totais[e] for e in ETAPAS]
    cores = ["#2a6f97", "#468faf", "#61a5c2", "#89c2d9"]
    fig, ax = plt.subplots(figsize=(9, 5))
    barras = ax.barh(NOMES_ETAPAS[::-1], valores[::-1], color=cores[::-1])
    rotulos = [f"{v:,}".replace(",", ".") + f"  ({taxa(v, valores[0])}%)" for v in valores][::-1]
    ax.bar_label(barras, labels=rotulos, padding=4, fontsize=9)
    ax.set_title("Funil de prospecção: total do período (dados fictícios)")
    ax.set_xlabel("Quantidade")
    ax.set_xlim(0, valores[0] * 1.2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)


def grafico_conversao_por_canal(por_canal, caminho):
    """Barras agrupadas com taxa de resposta, conversão em reunião e show rate por canal."""
    canais = list(por_canal.index)
    posicoes = range(len(canais))
    largura = 0.26
    series = [
        ("Taxa de resposta", "taxa_resposta", "#2a6f97"),
        ("Resposta → reunião agendada", "resposta_para_agendada", "#f4a261"),
        ("Show rate", "show_rate", "#2a9d8f"),
    ]
    fig, ax = plt.subplots(figsize=(9, 5))
    for i, (nome, coluna, cor) in enumerate(series):
        deslocamento = (i - 1) * largura
        barras = ax.bar([p + deslocamento for p in posicoes], por_canal[coluna], largura, label=nome, color=cor)
        ax.bar_label(barras, fmt="%.0f%%", padding=2, fontsize=8)
    ax.set_xticks(list(posicoes))
    ax.set_xticklabels(canais)
    ax.set_title("Conversão por canal (dados fictícios)")
    ax.set_ylabel("Taxa (%)")
    ax.set_ylim(0, 100)
    ax.legend(loc="upper right", fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)


def main():
    df = carregar_dados()
    print(f"Linhas carregadas: {len(df)} | semanas: {df['semana'].nunique()} | canais: {df['canal'].nunique()}")

    totais = resumo_geral(df)
    print("\nTotais do funil:")
    for etapa, nome in zip(ETAPAS, NOMES_ETAPAS):
        print(f"  {nome}: {totais[etapa]}")

    taxas = calcular_taxas(totais)
    print("\nTaxas gerais:")
    print(f"  Taxa de resposta: {taxas['taxa_resposta']}%")
    print(f"  Resposta -> reunião agendada: {taxas['resposta_para_agendada']}%")
    print(f"  Show rate (agendada -> realizada): {taxas['agendada_para_realizada']}%")
    print(f"  Contato -> reunião realizada: {taxas['contato_para_realizada']}%")

    por_canal = resumo_por_canal(df)
    print("\nResumo por canal:")
    print(por_canal.to_string())

    PASTA_DOCS.mkdir(exist_ok=True)
    grafico_funil_geral(totais, PASTA_DOCS / "funil_geral.png")
    grafico_conversao_por_canal(por_canal, PASTA_DOCS / "conversao_por_canal.png")
    print("\nGráficos salvos na pasta docs/")


if __name__ == "__main__":
    main()
