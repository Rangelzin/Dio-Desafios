# Evidência 02 — Nova Varredura e Validação do `lab/fixed/app.py`

## Metadados da Sessão

| Campo | Valor |
| :--- | :--- |
| **Data** | 19/12/2026 |
| **Harness** | Hermes Agent `v1.0.7` (`2026.9.24`, local `364f6582025d`) |
| **Modelo** | `nemotron-3-ultra-550b-a55b` (Nous Research) |
| **Arquivo analisado** | [`lab/fixed/app.py`](../lab/fixed/app.py) (somente leitura) |
| **Etapa do roteiro** | Passo 3 — Nova varredura para validar a mitigação do SQL Injection |

## Prompt enviado

```text
Atue como um Especialista em AppSec. Faça uma nova varredura no arquivo lab\fixed\app.py (sem editar o arquivo) para validar se a vulnerabilidade de SQL Injection foi realmente mitigada, explique o que acontece se um atacante tentar payloads como admin' -- e aponte se restou algum outro risco de segurança.
```

## Resumo da validação

- **Veredito:** SQL Injection **ELIMINADO** — mitigado por camadas independentes:
  1. Validação por allowlist regex (`^[a-zA-Z0-9_-]{3,32}$`) nas linhas 25 e 36.
  2. *Parameterized query* com placeholder `?` nas linhas 61–67 (`usuario` é tratado como dado, nunca como código SQL).
  3. Separação de responsabilidades nas linhas 70–73 (consulta apenas por `username`; verificação de senha fora da query).
- **Simulação do payload `admin' --`:** bloqueado ainda em `validar_entrada(...)`, retornando `"Acesso Negado: Usuário inválido..."` sem executar a query. Mesmo sem essa validação, o *prepared statement* buscaria literalmente o usuário `"admin' --"`, sem risco de injeção.
- **Riscos residuais apontados:**
  - **Alta:** stub `verificar_senha_segura` (linha 107) e ausência de rotina de hashing (`bcrypt`/`argon2` + salt) no cadastro de usuários.
  - **Média:** ausência de *rate limiting* / *account lockout* (permite força bruta contra usuário válido).
  - **Baixa:** *user enumeration* via timing com `bcrypt` (usuário inexistente pula o hash), *logging* de `username` (PII) em `WARNING` (linhas 50/79/82) e permissões de arquivo do SQLite local (`banco_de_dados.db`).
  - **Contextual:** necessidade de HTTPS/TLS 1.2+ e MFA/2FA (TOTP/WebAuthn) em produção.

## Transcrição da sessão no Hermes

````text
────────────────────────────────────────
❯ Atue como um Especialista em AppSec. Faça uma nova varredura no arquivo lab\fixed\app.py (sem editar o arquivo) para validar se a vulnerabilidade de SQL Injection foi realmente mitigada, explique o que acontece se um atacante tentar payloads como admin' -- e aponte se restou algum outro risco de segurança.
────────────────────────────────────────

────────────────────────────────────────
The user wants me to do a security review of the fixed file I just created, without editing
 it. I need to:
1. Read the fixed file again
2. Validate that SQL injection is mitigated
3. Explain what happens with payloads like `admin' --`
4. Point out any remaining security risks

Let me read the file first.
∴ Thought for 4s
────────────────────────────────────────

📖 Read app.py  1.1s

────────────────────────────────────────
Now I'll do a thorough security review of this fixed code.
∴ Thought for 0s
────────────────────────────────────────

────────────────────────────────────────
☤ Hermes
Varredura de segurança — lab\fixed\app.py

✅ SQL Injection mitigado

Camada: 1. Validação (allowlist)
Proteção: Regex ^[a-zA-Z0-9_-]{3,32}$ rejeita admin' -- (contém ' e espaço)
Linha: 25, 36
────────────────────────────────────────
Camada: 2. Parameterized query
Proteção: Placeholder ? — o driver SQLite trata usuario como dado, nunca como código
  SQL
Linha: 61-67
────────────────────────────────────────
Camada: 3. Separação de responsabilidades
Proteção: Query busca só por username; verificação de senha ocorre em Python com hash
Linha: 70-73

O que acontece com admin' --:

1. validar_entrada("admin' --", "x") → False (falha no regex)
2. Retorna "Acesso Negado: Usuário inválido..." — query NUNCA é executada
3. Log: WARNING "Tentativa de login com entrada inválida: usuario=admin' --"


Mesmo se a validação fosse removida, o prepared statement neutralizaria:
python
cursor.execute("SELECT ... WHERE username = ?", ("admin' --",))
Resultado: busca literal o usuário "admin' --" (que não existe)
Zero risco de injeção




⚠️ Riscos residuais / melhorias recomendadas

Risco: Stub de verificação de senha (verificar_senha_segura)
Severidade: ALTA
Detalhes: Linha 107: return hash_armazenado == "demo_hash" — compara plaintext
Mitigação: Substituir por bcrypt.checkpw() ou argon2.verify() em produção
────────────────────────────────────────
Risco: Senhas em plaintext no banco
Severidade: ALTA
Detalhes: Schema espera password_hash mas não há rotina de hashing no cadastro
Mitigação: Armazenar apenas hash (bcrypt/argon2/scrypt) com salt único por usuário
────────────────────────────────────────
Risco: Ausência de rate limiting / account lockout
Severidade: MÉDIA
Detalhes: Permite força-bruta ilimitada contra usuário válido
Mitigação: Implementar throttle (ex: 5 tentativas/15min) + lockout progressivo
────────────────────────────────────────
Risco: User enumeration via timing
Severidade: BAIXA
Detalhes: Código tenta igualar tempo (linha 81), mas bcrypt.checkpw() é
  intencionalmente lento — usuário inexistente pula o hash
Mitigação: Usar dummy hash para usuários inexistentes (constant-time)
────────────────────────────────────────
Risco: Logging de username em WARNING
Severidade: BAIXA
Detalhes: Linha 50/79/82 loga usuario — pode vazar em logs centrais
Mitigação: Sanitizar ou hashear no log; evitar PII em logs de segurança
────────────────────────────────────────
Risco: Conexão SQLite em arquivo local
Severidade: BAIXA
Detalhes: banco_de_dados.db no FS — permissões de arquivo importam
Mitigação: Definir chmod 600 no arquivo; preferir banco dedicado (PostgreSQL) em
  produção
────────────────────────────────────────
Risco: Sem HTTPS / transporte seguro
Severidade: CONTEXTUAL
Detalhes: Fora do escopo do arquivo, mas credenciais via HTTP = sniffing
Mitigação: Obrigar TLS 1.2+ em produção
────────────────────────────────────────
Risco: Sem MFA / 2FA
Severidade: CONTEXTUAL
Detalhes: Single factor apenas
Mitigação: Adicionar TOTP/WebAuthn para contas sensíveis



Veredito final

SQL Injection: ELIMINADO — duas camadas independentes (validação + prepared
statement) garantem que nenhum payload SQL execute.

Próximo passo obrigatório: substituir o stub verificar_senha_segura por bcrypt/argon2
real e garantir que o cadastro de usuários faça hash + salt antes de gravar no banco.
Sem isso, a aplicação continua insegura — só que por armazenamento de credenciais,
não por injeção.
────────────────────────────────────────

─ 1m01s · read 1 file · 12:03 PM
───────────────────────────────────────── Analisar vulnerabilidade crítica em app.py ─
❯ Ask anything, or type / for commands…
──────────────────────────────────────────────────────────────────────────────────────
 ☤ nemotron-3-ultra-550b-a55b · ~21.2K/1M · [░░░░░░░░░░] ~2% · ◎ 60.4% · ● live 28m...
````
