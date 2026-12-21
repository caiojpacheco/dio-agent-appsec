# Fundamentos de segurança

## Conceitos

- **Ativo:** o que se quer proteger (dados, conta, servidor).
- **Vulnerabilidade:** fraqueza que pode ser explorada.
- **Ameaça:** quem ou o que pode explorar a fraqueza.
- **Risco:** chance de a ameaça explorar a vulnerabilidade, combinada com o estrago causado.

## Tríade CID

- **Confidencialidade:** só quem pode, vê.
- **Integridade:** o dado não é alterado indevidamente.
- **Disponibilidade:** o serviço funciona quando é preciso.

## Matriz de severidade

É uma simplificação didática, não é CVSS.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

- **Impacto alto:** acesso a contas ou dados sensíveis, ou controle do sistema.
- **Probabilidade alta:** exposto a muita gente, fácil de explorar e sem proteção.

## Referências de classificação

- **CWE:** tipo de defeito (ex.: CWE-89, SQL Injection).
- **OWASP Top 10:** riscos mais comuns em aplicações web.
- **MITRE ATT&CK:** técnicas usadas por atacantes (ex.: T1190, Exploit Public-Facing Application).

## Boas práticas

- Trate toda entrada como não confiável; em SQL, use consultas parametrizadas.
- Guarde senhas com hash lento e salt, nunca em texto puro.
- Dê a cada conta e serviço o menor privilégio necessário.
- Mantenha sistemas atualizados e desligue o que não usa.
- Não coloque segredos no código nem no repositório.
- Registre eventos, faça backup e teste a restauração.
