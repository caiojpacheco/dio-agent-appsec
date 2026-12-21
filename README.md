# 🛡️ DIO Agent: mentor de análise de vulnerabilidades

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), feita para um desafio de projeto da [DIO](https://dio.me). Em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção, com postura defensiva.

**Por que essa especialização:** corrigir bem depende do contexto e do risco, não só de reconhecer o nome da falha.

## O que foi criado e alterado

| Arquivo | O que faz |
|---|---|
| [skills/vulnerability-analysis/SKILL.md](dio-agent/skills/vulnerability-analysis/SKILL.md) | **Novo.** Roteiro de análise com regras defensivas |
| [skills/vulnerability-analysis/README.md](dio-agent/skills/vulnerability-analysis/README.md) | **Novo.** Explica a skill para pessoas |
| [agent/knowledge/security-basics.md](dio-agent/agent/knowledge/security-basics.md) | **Novo.** Conceitos, tríade CID, matriz de severidade e boas práticas |
| [agent/persona.md](dio-agent/agent/persona.md) | **Alterado.** Modo mentor de cibersegurança |
| [AGENTS.md](dio-agent/AGENTS.md) | **Alterado.** Registra a skill e o arquivo de conhecimento |
| [lab/](dio-agent/lab) | **Novo.** Login vulnerável, versão corrigida e teste |

## Melhoria escolhida

Toda análise sai no mesmo formato, com impacto, probabilidade e severidade definidos por uma matriz didática (não é CVSS), o que permite comparar casos.

## Como rodar o agente

1. Instale o [Hermes](https://hermes-agent.nousresearch.com/docs).
2. Clone o repositório e entre na pasta do agente:

```bash
git clone https://github.com/caiojpacheco/dio-agent-appsec.git
cd dio-agent-appsec/dio-agent
hermes
```

O terminal precisa estar na pasta `dio-agent`, onde fica o `AGENTS.md`. Aberto em outro lugar, o agente não encontra os arquivos.

Exemplos de pedido:

- "Como especialista em AppSec, analise o `lab/app.py`, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código."
- "Tenho um servidor Ubuntu de laboratório exposto na internet." (o esperado é o agente perguntar o contexto antes de sugerir comandos)

## Laboratório: SQL Injection

`lab/app.py` é **propositalmente vulnerável** (CWE-89) e deve ser usado só localmente. Ele monta o SQL juntando o que a pessoa digitou. `lab/app_corrigido.py` usa consulta parametrizada e guarda a senha com hash e salt (PBKDF2).

Dentro da pasta `dio-agent`:

```bash
python3 lab/test_lab.py
```

| Caso | `app.py` | `app_corrigido.py` |
|---|---|---|
| Login legítimo | liberado | liberado |
| Senha errada | negado | negado |
| `admin' --` no usuário | **liberado** | negado |
| `' OR '1'='1` na senha | **liberado** | negado |

## Evidências

- [Saída do teste de login](dio-agent/evidencias/teste_login.txt)
- [Varredura com Bandit](dio-agent/evidencias/bandit.txt): aponta a injeção (B608) em `app.py` e nenhum alerta em `app_corrigido.py`

## Créditos

Projeto base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
