"""Testes simples para a análise do funil de prospecção."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from analise_funil import (  # noqa: E402
    calcular_taxas,
    carregar_dados,
    resumo_geral,
    resumo_por_canal,
    taxa,
)


def test_taxa_calcula_porcentagem():
    assert taxa(25, 200) == 12.5


def test_taxa_com_total_zero_nao_da_erro():
    assert taxa(0, 0) == 0.0


def test_base_tem_4_canais_e_etapas_em_ordem():
    df = carregar_dados()
    assert df["canal"].nunique() == 4
    # Cada etapa nunca pode ser maior que a anterior
    assert (df["respostas"] <= df["contatos"]).all()
    assert (df["reunioes_agendadas"] <= df["respostas"]).all()
    assert (df["reunioes_realizadas"] <= df["reunioes_agendadas"]).all()


def test_show_rate_geral():
    taxas = calcular_taxas({"contatos": 100, "respostas": 40, "reunioes_agendadas": 10, "reunioes_realizadas": 8})
    assert taxas["agendada_para_realizada"] == 80.0
    assert taxas["taxa_resposta"] == 40.0


def test_resumo_por_canal_soma_o_total():
    df = carregar_dados()
    por_canal = resumo_por_canal(df)
    assert por_canal["contatos"].sum() == resumo_geral(df)["contatos"]
    assert por_canal["show_rate"].between(0, 100).all()
