# Automação de Mensagens de Atendimento

Script em Python que gera mensagens personalizadas de atendimento ao cliente automaticamente, a partir de uma planilha de chamados/clientes — escolhendo o modelo certo de acordo com o status de cada um.

## O que ele faz

- Lê uma planilha (Excel ou CSV) com colunas `Nome`, `Protocolo`, `Status` e `Prazo`
- Escolhe automaticamente o modelo de mensagem certo para cada status (em andamento, concluído, atrasado, aguardando cliente)
- Preenche os dados de cada cliente no modelo escolhido
- Gera um único arquivo de texto com todas as mensagens prontas, separadas e identificadas por destinatário — só copiar e colar no e-mail, WhatsApp ou sistema de atendimento

## Por que fiz esse projeto

Em atendimento ao cliente, boa parte do tempo se perde escrevendo a mesma mensagem repetidas vezes, só trocando nome e prazo. Esse script elimina esse trabalho manual e ainda garante que a comunicação seja padronizada e sem erros de digitação.

## Como usar

```bash
pip install pandas openpyxl
python automacao_mensagens.py chamados.xlsx mensagens_geradas.txt
```

Também funciona com CSV:

```bash
python automacao_mensagens.py chamados.csv mensagens_geradas.txt
```

## Personalização

Os modelos de mensagem ficam no dicionário `MODELOS_POR_STATUS`, no início do script — é só editar o texto ou adicionar novos status conforme a necessidade do negócio.

## Exemplo

Este repositório inclui um exemplo real:

- `chamados_exemplo.xlsx` — planilha de entrada com 5 chamados em status diferentes
- `mensagens_geradas.txt` — resultado depois de rodar o script

## Tecnologias

- Python 3
- pandas
- openpyxl
