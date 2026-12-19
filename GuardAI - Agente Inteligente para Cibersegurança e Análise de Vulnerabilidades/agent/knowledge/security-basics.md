# Fundamentos de Segurança da Informação

Base de conhecimento de segurança para o agente usar definições consistentes durante explicações e análises de vulnerabilidades.

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados.

Exemplos comuns incluem uma consulta SQL montada por concatenação, um serviço desatualizado ou permissões excessivas.

## Ameaça

Uma ameaça representa algo que pode explorar uma vulnerabilidade.

Enquanto a vulnerabilidade é a fraqueza existente no ambiente, a ameaça é o agente ou evento capaz de explorá-la (como um atacante ou um malware).

## Risco

Risco é a combinação entre:

- probabilidade;
- impacto.

Essa relação orienta a classificação de severidade (**Baixa**, **Média**, **Alta** ou **Crítica**) utilizada na skill `skills/vulnerability-analysis/SKILL.md`.

## Princípios de Segurança

Conhecidos como **tríade CID**, esses três pilares ajudam a avaliar o impacto de uma falha:

### Confidencialidade

Garantir que apenas pessoas autorizadas tenham acesso.

Exemplo: proteger credenciais e dados sensíveis contra leitura indevida.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

Exemplo: evitar modificações não autorizadas em bancos de dados ou arquivos de configuração.

### Disponibilidade

Garantir que sistemas continuem funcionando.

Exemplo: manter serviços acessíveis para usuários legítimos, apoiando-se em backups e resiliência.

## Boas práticas

Medidas fundamentais para reduzir riscos e fortalecer a postura defensiva:

- manter sistemas atualizados;
- utilizar autenticação forte;
- aplicar menor privilégio;
- monitorar eventos;
- realizar backups;
- corrigir vulnerabilidades conhecidas.

## O que isso significa para o agente

- Conecte toda análise de segurança ao impacto sobre a **tríade CID**.
- Diferencie claramente **vulnerabilidade** (fraqueza), **ameaça** (o que explora) e **risco** (probabilidade × impacto).
- Priorize recomendações de defesa em profundidade e explique o motivo de cada boa prática.
- Reforce que testes e validações devem ocorrer apenas em código e ambientes próprios, de laboratório ou formalmente autorizados.
