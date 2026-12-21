# Análise de funil de prospecção

Análise de funil de prospecção (contatos, respostas, reuniões e show rate) por canal com pandas e matplotlib. Projeto iniciante.

## O problema

Uma equipe fictícia de prospecção ativa registrou, durante 10 semanas, os resultados de 4 canais: WhatsApp, Telefone, E-mail e LinkedIn. Queremos saber:

- Em qual etapa o funil mais perde oportunidades?
- Qual canal tem a melhor taxa de resposta?
- Qual canal tem o melhor **show rate**, ou seja, quantas reuniões agendadas realmente aconteceram?

## O que tem no projeto

```
analise-funil-prospeccao/
├── data/funil_prospeccao.csv   # 10 semanas x 4 canais (dados fictícios)
├── src/analise_funil.py        # script da análise
├── notebooks/analise.ipynb     # análise passo a passo, já executada
├── docs/                       # gráficos gerados
└── tests/                      # testes com pytest
```

Colunas da base: `semana`, `canal`, `contatos`, `respostas`, `reunioes_agendadas`, `reunioes_realizadas`.

Taxas calculadas:

| Taxa | Cálculo |
| --- | --- |
| Taxa de resposta | respostas ÷ contatos |
| Resposta → reunião agendada | reuniões agendadas ÷ respostas |
| Show rate | reuniões realizadas ÷ reuniões agendadas |
| Contato → reunião realizada | reuniões realizadas ÷ contatos |

## Gráficos

![Funil geral](docs/funil_geral.png)

![Conversão por canal](docs/conversao_por_canal.png)

O passo a passo, incluindo a evolução semanal, está no notebook [notebooks/analise.ipynb](notebooks/analise.ipynb).

## O que eu aprendi

- Organizar um funil de vendas em etapas e calcular a conversão entre elas.
- Agrupar por canal com `groupby` e comparar taxas, não só volumes.
- Evitar divisão por zero ao calcular taxas.
- Montar gráficos de barras horizontais e agrupadas com matplotlib.

## Como rodar

```bash
pip install -r requirements.txt
python src/analise_funil.py
pytest
```

Para abrir o notebook: `jupyter notebook notebooks/analise.ipynb` (instale com `pip install jupyter` se precisar).

## Aviso

Todos os dados são **fictícios** e foram criados apenas para estudo. Eles não representam resultados de nenhuma empresa.

## Licença

MIT © 2026 Higor Gonçalves
