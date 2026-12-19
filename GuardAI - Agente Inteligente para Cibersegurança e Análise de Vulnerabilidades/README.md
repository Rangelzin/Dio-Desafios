# GuardAI — Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades

![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)
![Desafio](https://img.shields.io/badge/DIO-Cybersecurity-blue)
![Harness](https://img.shields.io/badge/Harness-Hermes-informational)
![Foco](https://img.shields.io/badge/Foco-AppSec%20%26%20SQL%20Injection-critical)

> **Aviso Legal e Uso Ético:** Todos os testes e códigos deste projeto usam **exclusivamente código próprio e ambientes de laboratório locais**, com fins educacionais, como parte do desafio final da DIO. Nunca teste ou explore sistemas sem autorização formal e explícita.

---

## Sumário

1. [Visão Geral](#visão-geral)
2. [Entregáveis do Desafio](#entregáveis-do-desafio)
3. [Como o Agente Funciona](#como-o-agente-funciona)
4. [Estrutura do Repositório](#estrutura-do-repositório)
5. [Arquivos Criados ou Alterados](#arquivos-criados-ou-alterados)
6. [Pré-requisitos](#pré-requisitos)
7. [Como Rodar o Agente no Hermes](#como-rodar-o-agente-no-hermes)
8. [Roteiro do Laboratório](#roteiro-do-laboratório)
9. [Melhoria Escolhida](#melhoria-escolhida)
10. [Evidências](#evidências)
11. [Lições Aprendidas](#lições-aprendidas)
12. [Referências](#referências)

---

## Visão Geral

O **GuardAI** é uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) voltada para **cibersegurança e análise de vulnerabilidades**.

Em vez de responder diretamente com soluções prontas, o agente foi projetado para atuar como um mentor de segurança: entender o contexto primeiro, avaliar **impacto, probabilidade e severidade** e orientar a correção de forma defensiva.

> Nenhum modelo de IA é treinado neste projeto: o agente aprende e muda de comportamento a partir do que está escrito nos arquivos Markdown (`AGENTS.md`, `agent/persona.md`, `agent/knowledge/` e `skills/`).

### Por que essa especialização?

Transformar um agente genérico em um mentor estruturado de AppSec permite praticar raciocínio de segurança defensiva, evitando respostas apressadas sem contexto e conectando falhas reais a boas práticas e técnicas conhecidas (como o MITRE ATT&CK).

O README original do DIO Agent foi preservado para consulta em [`docs/dio-agent-original.md`](./docs/dio-agent-original.md).

---

## Entregáveis do Desafio

- [x] Skill `vulnerability-analysis` com [`SKILL.md`](./skills/vulnerability-analysis/SKILL.md) (incluindo `name` e `description`) e [`README.md`](./skills/vulnerability-analysis/README.md)
- [x] Base de conhecimento [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md) (vulnerabilidade, ameaça, risco, tríade CID e boas práticas)
- [x] Trecho voltado para segurança em [`agent/persona.md`](./agent/persona.md)
- [x] Registro da nova skill na tabela de skills do [`AGENTS.md`](./AGENTS.md)
- [x] Código vulnerável em [`lab/vulnerable/app.py`](./lab/vulnerable/app.py)
- [x] Código corrigido com consulta parametrizada em [`lab/fixed/app.py`](./lab/fixed/app.py)
- [x] Cenário de teste do servidor Ubuntu de laboratório em [`scenarios/ubuntu-lab-exposto.md`](./scenarios/ubuntu-lab-exposto.md)
- [x] Evidências e transcrições dos testes em [`evidencias/`](./evidencias/README.md)

---

## Como o Agente Funciona

```mermaid
flowchart LR
    H["Harness (Hermes)"] --> A["AGENTS.md"]
    A --> P["agent/persona.md"]
    A --> K["agent/knowledge/"]
    A --> S["skills/*/SKILL.md"]
```

Ao abrir o harness na raiz deste projeto, ele lê o [`AGENTS.md`](./AGENTS.md), que define o papel do agente, aponta para a persona, a base de conhecimento e a tabela de skills disponíveis.

---

## Estrutura do Repositório

```text
GuardAI - Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades/
├── README.md                              Documentação principal do projeto GuardAI
├── AGENTS.md                              Definição do agente com skill e base de segurança [ALTERADO]
├── CLAUDE.md                              Atalho para o Claude Code
├── agent/
│   ├── persona.md                         Personalidade, tom e especialização em segurança [ALTERADO]
│   └── knowledge/
│       ├── dio-platform.md                Contexto sobre a plataforma DIO
│       ├── learning-experiences.md        Tipos de experiência educacional da DIO
│       └── security-basics.md             Fundamentos de segurança da informação [NOVO]
├── skills/
│   ├── README.md                          Guia sobre como criar skills
│   ├── ai-builder-path/SKILL.md           Skill original do DIO Agent
│   ├── explain-concept/SKILL.md           Skill original do DIO Agent
│   ├── portfolio-review/SKILL.md          Skill original do DIO Agent
│   ├── study-plan/SKILL.md                Skill original do DIO Agent
│   ├── unblock-challenge/SKILL.md         Skill original do DIO Agent
│   ├── web-search/SKILL.md                Skill original do DIO Agent
│   └── vulnerability-analysis/            Nova skill de segurança [NOVO]
│       ├── SKILL.md                       Roteiro defensivo para o agente
│       └── README.md                      Explicação da skill para pessoas
├── lab/                                   Laboratório local de SQL Injection
│   ├── README.md                          Instruções, comparativo e aviso ético
│   ├── vulnerable/
│   │   └── app.py                         Login vulnerável a SQL Injection
│   └── fixed/
│       └── app.py                         Login corrigido com parameterized query
├── scenarios/
│   └── ubuntu-lab-exposto.md              Cenário de servidor Ubuntu exposto [NOVO]
├── evidencias/
│   ├── README.md                          Índice de evidências e transcrições
│   ├── 01-analise-e-correcao-app-py.md    Transcrição da análise e correção do app.py [NOVO]
│   ├── 02-nova-varredura-fixed-app-py.md  Transcrição da nova varredura e validação do app.py [NOVO]
│   └── 03-cenario-ubuntu-laboratorio.md   Transcrição do cenário Ubuntu de laboratório [NOVO]
└── docs/
    ├── glossary.md                        Glossário de termos do DIO Agent
    ├── youcom-mcp.md                      Como conectar a busca do You.com
    └── dio-agent-original.md              README original do DIO Agent
```

---

## Arquivos Criados ou Alterados

| Arquivo | Tipo | Status |
| :--- | :--- | :--- |
| [`skills/vulnerability-analysis/SKILL.md`](./skills/vulnerability-analysis/SKILL.md) | Criado | ✅ Concluído |
| [`skills/vulnerability-analysis/README.md`](./skills/vulnerability-analysis/README.md) | Criado | ✅ Concluído |
| [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md) | Criado | ✅ Concluído |
| [`agent/persona.md`](./agent/persona.md) | Alterado | ✅ Concluído |
| [`AGENTS.md`](./AGENTS.md) | Alterado | ✅ Concluído |
| [`lab/README.md`](./lab/README.md) | Criado | ✅ Concluído |
| [`lab/vulnerable/app.py`](./lab/vulnerable/app.py) | Criado | ✅ Concluído |
| [`lab/fixed/app.py`](./lab/fixed/app.py) | Criado | ✅ Concluído |
| [`scenarios/ubuntu-lab-exposto.md`](./scenarios/ubuntu-lab-exposto.md) | Criado | ✅ Concluído |
| [`evidencias/01-analise-e-correcao-app-py.md`](./evidencias/01-analise-e-correcao-app-py.md) | Criado | ✅ Concluído |
| [`evidencias/02-nova-varredura-fixed-app-py.md`](./evidencias/02-nova-varredura-fixed-app-py.md) | Criado | ✅ Concluído |
| [`evidencias/03-cenario-ubuntu-laboratorio.md`](./evidencias/03-cenario-ubuntu-laboratorio.md) | Criado | ✅ Concluído |
| [`evidencias/README.md`](./evidencias/README.md) | Criado | ✅ Concluído |
| [`docs/dio-agent-original.md`](./docs/dio-agent-original.md) | Movido | ✅ Concluído |

---

## Pré-requisitos

- **Hermes** instalado conforme a [documentação oficial](https://hermes-agent.nousresearch.com/docs)
- **Python 3.10+** (para executar os scripts do laboratório local)
- **Git**
- **VS Code** (terminal integrado recomendado)

---

## Como Rodar o Agente no Hermes

1. Abra o terminal do VS Code na raiz do repositório `dio-desafios`.
2. Navegue até a pasta deste projeto (onde está o arquivo `AGENTS.md`):

```bash
cd ".\GuardAI - Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades"
```

3. Inicie o Hermes dentro dessa pasta:

```bash
hermes
```

> **⚠️ Atenção:** Sempre rode o `hermes` em um terminal aberto **nesta pasta**. Se ele for executado fora dela, não encontrará o `AGENTS.md`, a persona, a base de conhecimento nem as skills do projeto.

---

## Roteiro do Laboratório

1. **Preparar o ambiente** — instalar o Hermes e organizar a estrutura base do DIO Agent neste diretório. *(✅ Concluído — Hermes Agent v1.0.7 rodando na pasta do projeto)*
2. **Testar com código vulnerável** — implementar `lab/vulnerable/app.py` e pedir ao agente (como especialista em AppSec) que identifique a falha, explique a exploração, cite a técnica do **MITRE ATT&CK** e reescreva o código. *(✅ Concluído — ver [evidência 01](./evidencias/01-analise-e-correcao-app-py.md))*
3. **Corrigir e validar** — aplicar a consulta parametrizada em `lab/fixed/app.py` e pedir uma nova varredura para confirmar a mitigação do SQL Injection. *(✅ Concluído — ver [evidência 02](./evidencias/02-nova-varredura-fixed-app-py.md))*
4. **Ensinar a habilidade** — finalizar `skills/vulnerability-analysis/`, `agent/knowledge/security-basics.md`, o trecho em `agent/persona.md` e o registro no `AGENTS.md`. *(✅ Concluído)*
5. **Conversar com o agente** — testar o cenário do servidor Ubuntu de laboratório exposto na internet ([`scenarios/ubuntu-lab-exposto.md`](./scenarios/ubuntu-lab-exposto.md)) e verificar se o agente pergunta o contexto antes de sugerir qualquer comando. *(✅ Concluído — ver [cenário](./scenarios/ubuntu-lab-exposto.md) e [evidência 03](./evidencias/03-cenario-ubuntu-laboratorio.md))*

---

## Melhoria Escolhida

Refinamento da skill [`vulnerability-analysis`](./skills/vulnerability-analysis/SKILL.md) com foco em segurança defensiva e previsibilidade:

- **Regra de parada explícita** na etapa 1 para coletar contexto antes de diagnosticar ou sugerir comandos.
- **Conexão obrigatória com a tríade CID** e classificação justificada de impacto, probabilidade e severidade.
- **Validação pós-correção** (reteste/nova varredura) integrada ao fluxo da skill.
- **Formato estruturado de resposta** aplicado somente após o contexto estar claro.
- **Proteção contra alucinações técnicas**, proibindo inventar CVEs, CWEs ou códigos do MITRE ATT&CK.

Ideias do desafio para evoluções futuras:

- Skill de testes de segurança
- Skill que monta uma trilha de estudos em cibersegurança
- Testar a skill com outros cenários (configuração insegura ou infraestrutura)
- Integrar a revisão ao fluxo de desenvolvimento (DevSecOps)

---

## Evidências

As transcrições e registros dos testes ficam organizados na pasta [`evidencias/`](./evidencias/README.md).

### Transcrições registradas

- [x] [`01-analise-e-correcao-app-py.md`](./evidencias/01-analise-e-correcao-app-py.md) — análise do `lab/vulnerable/app.py` e geração de `lab/fixed/app.py`
- [x] [`02-nova-varredura-fixed-app-py.md`](./evidencias/02-nova-varredura-fixed-app-py.md) — nova varredura confirmando mitigação do SQL Injection e listando riscos residuais
- [x] [`03-cenario-ubuntu-laboratorio.md`](./evidencias/03-cenario-ubuntu-laboratorio.md) — teste do cenário do servidor Ubuntu de laboratório (Turno 1 e Turno 2)

---

## Lições Aprendidas

1. **Especializar um agente não exige treinar um modelo:** alterações objetivas em `AGENTS.md`, `agent/persona.md`, `agent/knowledge/` e `skills/` moldam o comportamento e o tom do agente.
2. **O ciclo identificar → corrigir → retestar fecha o raciocínio de AppSec:** no laboratório de SQL Injection, a nova varredura confirmou a mitigação da falha principal e ainda destacou riscos residuais (como hashing de senhas com `bcrypt`/`argon2` e *rate limiting*).
3. **Defesa em profundidade importa mesmo em laboratório:** tanto no código (`validar_entrada` + *parameterized query*) quanto no servidor Ubuntu (firewall → SSH → atualizações → aplicações → logs/backup), múltiplas camadas independentes reduzem a superfície de ataque.
4. **O contexto do harness faz diferença prática:** o Hermes precisa ser iniciado na pasta raiz do projeto (`AGENTS.md`) e reiniciado após editar instruções ou skills para carregar as mudanças desde o primeiro turno da conversa.
5. **Perguntar antes de agir evita recomendações genéricas ou arriscadas:** coletar contexto sobre ambiente, exposição e objetivo transforma uma lista de comandos em uma mentoria útil e segura.

---

## Referências

- [Repositório base — DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Documentação do Hermes](https://hermes-agent.nousresearch.com/docs)
- [OWASP — SQL Injection](https://owasp.org/www-community/attacks/SQL_Injection)
- [OWASP Top 10 — Injection](https://owasp.org/www-project-top-ten/)
- [OWASP — Query Parameterization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html)
- [MITRE ATT&CK — T1190: Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)
