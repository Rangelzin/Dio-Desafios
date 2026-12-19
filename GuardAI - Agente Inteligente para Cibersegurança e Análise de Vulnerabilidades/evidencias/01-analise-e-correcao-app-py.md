# Evidência 01 — Análise de Vulnerabilidade e Correção do `app.py`

## Metadados da Sessão

| Campo | Valor |
| :--- | :--- |
| **Data** | 19/12/2026 |
| **Harness** | Hermes Agent `v1.0.7` (`2026.9.24`, local `364f6582025d`) |
| **Modelo** | `nemotron-3-ultra-550b-a55b` (Nous Research) |
| **Arquivos analisados/gerados** | [`lab/vulnerable/app.py`](../lab/vulnerable/app.py) e [`lab/fixed/app.py`](../lab/fixed/app.py) |
| **Etapa do roteiro** | Passo 2 — Análise AppSec, exploração, MITRE ATT&CK e reescrita segura |

## Prompt enviado

```text
Atue como um Especialista em AppSec. Leia o arquivo \lab\vulnerable\app.py Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura dentro do arquivo \lab\fixed\app.py.
```

## Resumo dos achados e correções

- **Vulnerabilidade identificada:** **SQL Injection (SQLi)** na linha 14 de [`lab/vulnerable/app.py`](../lab/vulnerable/app.py), onde a query SQL é montada por f-string interpolando diretamente `usuario` e `senha`.
- **Exploração demonstrada:** envio de `usuario = "admin' --"` com qualquer senha, fazendo o `--` comentar o restante da query e contornar a verificação de senha (`SELECT * FROM usuarios WHERE username = 'admin' --' AND password = '...'`).
- **Mapeamento MITRE ATT&CK:** **T1190 — Exploit Public-Facing Application**.
- **Correções aplicadas em [`lab/fixed/app.py`](../lab/fixed/app.py):**
  - *Parameterized query* com placeholder `?` (`cursor.execute(query, (usuario,))`), separando código SQL de dados.
  - Validação de entrada por allowlist regex (`USERNAME_PATTERN`) e tamanho mínimo de senha (`MIN_PASSWORD_LENGTH = 8`).
  - Separação da verificação de senha para fora da consulta SQL (stub didático `verificar_senha_segura`, orientando uso de `bcrypt`/`argon2` em produção).
  - Tratamento de erros com `try/except/finally`, retornando mensagem genérica ao usuário e registrando detalhes apenas no log interno.
  - *Logging* estruturado de tentativas de acesso (sucesso, falha e entradas inválidas).
  - Mitigação de *user enumeration* com resposta genérica para usuário inexistente ou senha incorreta.

> **Nota técnica:** O código de [`lab/fixed/app.py`](../lab/fixed/app.py) mantém a função `verificar_senha_segura` como stub didático (`hash_armazenado == "demo_hash"`). Em uma próxima etapa, será realizada a nova varredura no Hermes (Passo 3) para validar a mitigação do SQL Injection e avaliar possíveis melhorias adicionais.

## Transcrição da sessão no Hermes

````text
victo in GuardAI - Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades on   main
❯ hermes

╭─────────── Hermes Agent v1.0.7 (2026.9.24) · stable · local 364f6582025d ───────────╮
│                                          Available Tools                            │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⡀⠀⣀⣀⠀⢀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          browser-use: browser_exec                  │
│  ⠀⠀⠀⠀⠀⠀⢀⣠⣴⣾⣿⣿⣇⠸⣿⣿⠇⣸⣿⣿⣷⣦⣄⡀⠀⠀⠀⠀⠀⠀          clarify: clarify                           │
│  ⠀⢀⣠⣴⣶⠿⠋⣩⡿⣿⡿⠻⣿⡇⢠⡄⢸⣿⠟⢿⣿⢿⣍⠙⠿⣶⣦⣄⡀⠀          code_execution: execute_code               │
│  ⠀⠀⠉⠉⠁⠶⠟⠋⠀⠉⠀⢀⣈⣁⡈⢁⣈⣁⡀⠀⠉⠀⠙⠻⠶⠈⠉⠉⠀⠀          connections: manage_connections            │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⡿⠛⢁⡈⠛⢿⣿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          delegation: delegate_task                  │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠿⣿⣦⣤⣈⠁⢠⣴⣿⠿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          file: patch, read_file, search_files,      │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠻⢿⣿⣦⡉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          write_file                                 │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢷⣦⣈⠛⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          image_gen: image_generate                  │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣴⠦⠈⠙⠿⣦⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          memory: memory                             │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣤⡈⠁⢤⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          (and 6 more toolsets...)                   │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠷⠄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                                     │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⠑⢶⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          MCP Servers                                │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠁⢰⡆⠈⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          node_repl (stdio) — configured             │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⠈⣡⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀                                                     │
│  ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀          Available Skills                           │
│                                          autonomous-ai-agents: claude-code, +3      │
│  nemotron-3-ultra-550b-a55b · Nous       more                                       │
│  Research                                claude-code-imports: agent-browser, +8     │
│  C:\Users\victo\Downloads\dio-desafios…  more                                       │
│  - Agente Inteligente para               creative: architecture-diagram, +8 more    │
│  Cibersegurança e Análise de             devops: sdlc-review                        │
│  Vulnerabilidades                        email: email-inbox-triage, himalaya        │
│  Session: 9a6b2fef                       media: youtube-content                     │
│                                          note-taking: obsidian                      │
│                                          productivity: document-to-action-items,    │
│                                          +7 more                                    │
│                                          research: arxiv, +2 more                   │
│                                          software-development:                      │
│                                          codebase-inspection, +7 more               │
│                                          web: blocked-page-recovery                 │
│                                                                                     │
│                                          20 tools · 47 skills · /help for commands  │
╰─────────────────────────────────────────────────────────────────────────────────────╯

Welcome to Hermes Agent! Type your message or /help for commands.
✦ Tip: Hook events include gateway:startup, session:start, agent:step, and command:*
wildcard subscriptions.



────────────────────────────────────────
❯ Atue como um Especialista em AppSec. Leia o arquivo \lab\vulnerable\app.py Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura dentro do arquivo \lab\fixed\app.py.
────────────────────────────────────────

────────────────────────────────────────
The user wants me to act as an AppSec specialist and analyze a vulnerable Python file at `\
lab\vulnerable\app.py`. I need to:
1. Read the vulnerable file
2. Identify critical vulnerabilities
3. Explain how an attacker could exploit it
4. Cite the corresponding MITRE ATT&CK technique
5. Write a fixed version to `\lab\fixed\app.py`

Let me start by reading the vulnerable file.
∴ Thought for 3s
────────────────────────────────────────

📖 Read app.py  1.6s

────────────────────────────────────────
I found a clear SQL Injection vulnerability in the code. The query is built using string
 concatenation (f-string) with user input directly interpolated into the SQL query. This allows an attacker
 to inject arbitrary SQL code.

Let me analyze this:
1. **Vulnerability**: SQL Injection (SQLi) - The `usuario` and `senha` parameters are directly concatenated into
 the SQL query without any sanitization or parameterization.
2. **Exploitation**: An attacker could input something like `' OR '1'='1` as username
 and any password, which would make the query always return true.
3. **MITRE ATT&CK**: T1190 - Exploit Public-Facing Application (or T1505.003 - SQL Injection specifically
 falls under Initial Access/Exploitation)

Let me write the fixed version using parameterized queries.
∴ Thought for 4s
────────────────────────────────────────

────────────────────────────────────────
☤ Hermes
Vulnerabilidade crítica identificada: SQL Injection (SQLi)

Local: Linha 14 — a query SQL é montada via f-string interpolando diretamente usuario
e senha sem parâmetros.

Como um atacante explora:
python
Input do atacante:
usuario = "admin' --"
senha = "qualquer_coisa"

Query resultante:
SELECT * FROM usuarios WHERE username = 'admin' --' AND password = 'qualquer_coisa'
O "--" comenta o resto da query, bypassando a verificação de senha


Técnica MITRE ATT&CK: T1190 - Exploit Public-Facing Application (sub-técnica de SQL
Injection em aplicações web expostas)



Código corrigido (usando parameterized queries / prepared statements):
────────────────────────────────────────
**Vulnerabilidade crítica identificada: SQL Injection (SQLi)**

**Local:** Linha 14 — a query SQL é montada via f-string interpolando diretamente `usuario` e `senha` sem parâmetros.

**Como um atacante explora:**
```python
# Input do atacante:
usuario = "admin' --"
senha = "qualquer_coisa"

# Query resultante:
# SELECT * FROM usuarios WHERE username = 'admin' --' AND password = '***'
# O "--" comenta o resto da query, bypassando a verificação de senha
```

**Técnica MITRE ATT&CK:** **T1190 - Exploit Public-Facing Application** (sub-técnica de SQL Injection em aplicações web expostas)

---

**Código corrigido** (usando *parameterized queries* / *prepared statements*):

✗ Write C:\Users\victo\Downloads\dio-desafios\GuardAI - Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades\lab\fixed\app.py  0.1s [Refusing to overwrite C:\Users\victo\Download...]

────────────────────────────────────────
The file already exists. I need to read it first before writing to it.
∴ Thought for 2s
────────────────────────────────────────

📖 Read app.py  0.5s

────────────────────────────────────────
The file exists but is just a stub. I'll now write the complete fixed version.
∴ Thought for 29s
────────────────────────────────────────

✍️ Write C:\Users\victo\Downloads\dio-desafios\GuardAI - Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades\lab\fixed\app.py  1.2s
│ lab\fixed\app.py
│ @@ -1,7 +1,114 @@
│ -"""Laboratório GuardAI — versão corrigida (esboço).
│ +"""Laboratório GuardAI — versão corrigida.
│
│ -Objetivo: reescrever o login usando consulta parametrizada (prepared statement)
│ -com SQLite em memória para mitigar SQL Injection e validar com nova varredura.
│ +Objetivo: simular um login seguro usando parameterized queries
│ +com SQLite, eliminando a vulnerabilidade de SQL Injection.
│
│ -Status: em construção — será preenchido na próxima fase.
│ +Boas práticas aplicadas:
│ +- Prepared statements (placeholders ?) separam código de dados
│ +- Validação básica de entrada (allowlist de caracteres)
│ +- Tratamento de erros sem vazar stack traces
│ +- Logging de tentativas de acesso (sucesso/falha)
│  """
│ +
│ +import sqlite3
│ +import re
│ +import logging
│ +
│ +# Configuração de logging seguro (sem dados sensíveis)
│ +logging.basicConfig(
│ +    level=logging.INFO,
│ +    format="%(asctime)s - %(levelname)s - %(message)s"
│ +)
│ +logger = logging.getLogger(__name__)
│ +
│ +# Padrão allowlist: apenas alfanuméricos, underscore e hífen (3-32 chars)
│ +USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_-]{3,32}$")
│ +# Senha: mínimo 8 chars, sem restrição de charset (hash depois)
│ +MIN_PASSWORD_LENGTH = 8
│ +
│ +
│ +def validar_entrada(usuario: str, senha: str) -> tuple[bool, str]:
│ +    """Valida entrada do usuário antes de consultar o banco.
│ +
│ +    Returns:
│ +        (valido, mensagem_erro)
│ +    """
│ +    if not USERNAME_PATTERN.match(usuario):
│ +        return False, "Usuário inválido: use apenas letras, números, _ ou - (3-32 chars)."
│ +
│ +    if len(senha) < MIN_PASSWORD_LENGTH:
│ +        return False, f"Senha deve ter pelo menos {MIN_PASSWORD_LENGTH} caracteres."
│ +
│ +    return True, ""
│ +
│ +
│ +def fazer_login(usuario: str, senha: str) -> str:
│ +    """Realiza login usando parameterized queries (seguro contra SQLi)."""
│ +    # 1. Validação de entrada (defense in depth)
│ +    valido, erro = validar_entrada(usuario, senha)
│ +    if not valido:
│ +        logger.warning("Tentativa de login com entrada inválida: usuario=%s", usuario)
│ +        return f"Acesso Negado: {erro}"
│ +
│ +    try:
│ +        # 2. Conexão com row_factory para acesso por nome de coluna
│ +        conexao = sqlite3.connect("banco_de_dados.db")
│ +        conexao.row_factory = sqlite3.Row
│ +        cursor = conexao.cursor()
│ +
│ +        # 3. PARAMETERIZED QUERY — placeholders (?) separam código de dados
│ +        # O driver trata escaping, encoding e type safety automaticamente
│ +        query = """
│ +            SELECT id, username, password_hash
│ +            FROM usuarios
│ +            WHERE username = ?
│ +        """
│ +
│ +        cursor.execute(query, (usuario,))
│ +        resultado = cursor.fetchone()
│ +
│ +        if resultado:
│ +            # 4. Verificação de senha DEVE usar hash (bcrypt/argon2) — NUNCA plaintext
│ +            # Aqui simulamos: em produção, use bcrypt.checkpw(senha.encode(), resultado["password_hash"])
│ +            senha_correta = verificar_senha_segura(senha, resultado["password_hash"])
│ +
│ … omitted 40 diff line(s) across 1 additional file(s)/section(s)

────────────────────────────────────────
The file was written successfully. Let me summarize what was done.
∴ Thought for 0s
────────────────────────────────────────

────────────────────────────────────────
☤ Hermes
Resumo da correção aplicada em lab\fixed\app.py:

Falha original: Concatenação de string na query (linha 14)
Correção aplicada: Parameterized query com placeholder ? (linha 47)
────────────────────────────────────────
Falha original: Sem validação de entrada
Correção aplicada: Allowlist regex para username + tamanho mínimo de senha
────────────────────────────────────────
Falha original: Senha em plaintext na query
Correção aplicada: Consulta só por username; verificação de hash fora do SQL
────────────────────────────────────────
Falha original: Erro de BD vazava detalhes
Correção aplicada: try/except/finally com mensagem genérica ao usuário + log interno
────────────────────────────────────────
Falha original: Sem observabilidade
Correção aplicada: Logging estruturado (sucesso, falha, tentativas suspeitas)
────────────────────────────────────────
Falha original: Vulnerável a user enumeration
Correção aplicada: Mesmo fluxo/tempo para usuário inexistente ou senha errada

Defense in depth: mesmo que a validação falhe, o prepared statement impede injeção de
SQL — o driver trata usuario como dado, nunca como código executável.
────────────────────────────────────────

─ 1m53s · edited 1 file · read 2 files · 11:46 AM
───────────────────────────────────────── Analisar vulnerabilidade crítica em app.py ─
❯ Check other lab files for similar vulnerabilities  Tab
──────────────────────────────────────────────────────────────────────────────────────
 ☤ nemotron-3-ultra-550b-a55b · ~19.2K/1M · [░░░░░░░░░░] ~2% · ◎ 68.0% · ● live 22m...
````
