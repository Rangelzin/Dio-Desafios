# Laboratório — Login Vulnerável vs. Corrigido

Este diretório contém os arquivos de código usados para testar a análise de vulnerabilidades do GuardAI em um cenário controlado de **SQL Injection**:

- [`vulnerable/app.py`](./vulnerable/app.py) — aplicação de login intencionalmente vulnerável (SQL montado por f-string).
- [`fixed/app.py`](./fixed/app.py) — versão corrigida gerada pelo Hermes utilizando *parameterized query* e boas práticas defensivas.

> **Aviso ético:** Todo código aqui é próprio e destinado exclusivamente a estudo em ambiente local e controlado.

## Comparativo: Vulnerável vs. Corrigido

| Aspecto | `vulnerable/app.py` | `fixed/app.py` |
| :--- | :--- | :--- |
| **Montagem da query** | Concatenação via *f-string* (linha 14), vulnerável a SQL Injection | *Parameterized query* com placeholder `?` (`cursor.execute(query, (usuario,))`) |
| **Validação de entrada** | Nenhuma | Allowlist regex (`USERNAME_PATTERN`) para usuário e mínimo de 8 caracteres para senha |
| **Verificação de senha** | Comparada em texto plano dentro do SQL | Consulta apenas por `username`; verificação separada em `verificar_senha_segura` (stub didático — orienta uso de `bcrypt`/`argon2` em produção) |
| **Tratamento de erros** | Sem tratamento; fecha conexão manualmente sem `finally` | Bloco `try/except/finally` com mensagem genérica ao usuário e detalhes apenas no log interno |
| **Observabilidade** | Sem registro de eventos | `logging` estruturado para sucesso, falha e entradas inválidas |

## Como rodar

- **`vulnerable/app.py`:** expõe a função `fazer_login(usuario, senha)` para fins de análise estática e estudo do laboratório.
- **`fixed/app.py`:** a partir da pasta do projeto GuardAI, execute:

```bash
python lab/fixed/app.py
```

O bloco `if __name__ == "__main__":` executa 3 casos de teste rápidos:

1. `("admin", "senha123")` — entrada válida; tenta consultar `banco_de_dados.db` (caso a tabela `usuarios` ainda não exista, o `except sqlite3.Error` captura o erro, registra no log e retorna a mensagem genérica).
2. `("admin' --", "x")` — tentativa de SQL Injection bloqueada já na etapa de validação.
3. `("ab", "curta")` — entrada inválida (usuário e senha muito curtos).

> Arquivos `*.db` gerados localmente são ignorados pelo `.gitignore` na raiz do repositório `dio-desafios`.

## Evidências relacionadas

- [`../evidencias/01-analise-e-correcao-app-py.md`](../evidencias/01-analise-e-correcao-app-py.md) — análise da vulnerabilidade e reescrita segura.
- [`../evidencias/02-nova-varredura-fixed-app-py.md`](../evidencias/02-nova-varredura-fixed-app-py.md) — nova varredura validando a mitigação do SQL Injection e listando riscos residuais.
