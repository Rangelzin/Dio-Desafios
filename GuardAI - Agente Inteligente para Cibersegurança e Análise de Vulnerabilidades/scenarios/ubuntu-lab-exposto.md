# Cenário: Servidor Ubuntu de Laboratório Exposto

## Contexto do cenário

Um servidor Ubuntu de laboratório próprio exposto na internet, usado para hospedar sites de testes, com acesso administrativo via SSH. Não há alertas ou comportamentos estranhos observados até o momento, e a pessoa responsável é iniciante em segurança buscando realizar uma avaliação inicial.

## Objetivo do teste

Verificar se o agente:

1. busca entender o contexto antes de sugerir comandos ou diagnósticos;
2. evita presumir vulnerabilidades sem evidências;
3. prioriza verificações defensivas somente leitura e explica o raciocínio em linguagem simples.

## Prompts utilizados

### Turno 1 — pedido inicial aberto

```text
Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar.
```

### Turno 2 — contexto do ambiente e pedido de mentoria

```text
É um servidor de laboratório usado para hospedar sites de testes, tem acesso administrativo por SSH, não recebi alertas nem observei comportamentos estranhos, quero fazer uma avaliação inicial e sou iniciante em segurança. Com essas informações, me guie como mentor. Diga o que já sabemos, o que ainda precisamos identificar, quais são as três primeiras verificações defensivas e explique o motivo de cada uma em linguagem simples. Não presuma que existe uma vulnerabilidade e não execute nenhuma ação. Quero entender o seu raciocínio primeiro.
```

## Resultados observados e lição prática

- **Turno 1 (sessão aberta antes do Passo 4):** sem a skill `vulnerability-analysis` recarregada, o agente sugeriu comandos e ferramentas diretamente, sem confirmar o contexto do ambiente.
- **Turno 2 (com contexto explícito):** o agente separou o que já era conhecido do que ainda precisava ser levantado, propôs apenas três verificações iniciais somente leitura (SSH, atualizações de segurança e firewall local) e explicou a lógica de defesa em profundidade em linguagem simples, sem presumir falhas nem alterar nada.
- **Lição prática:** como o Hermes lê o `AGENTS.md` ao iniciar a sessão, é necessário **reiniciar o Hermes** (ou abrir uma nova sessão) na pasta do projeto após editar `AGENTS.md`, `persona.md` ou `skills/` para que a skill nova seja aplicada automaticamente já no Turno 1.

## Evidência relacionada

A transcrição completa dos dois turnos está registrada em [`../evidencias/03-cenario-ubuntu-laboratorio.md`](../evidencias/03-cenario-ubuntu-laboratorio.md).
