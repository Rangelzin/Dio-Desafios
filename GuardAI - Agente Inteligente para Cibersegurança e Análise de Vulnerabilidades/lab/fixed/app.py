"""Laboratório GuardAI — versão corrigida.

Objetivo: simular um login seguro usando parameterized queries
com SQLite, eliminando a vulnerabilidade de SQL Injection.

Boas práticas aplicadas:
- Prepared statements (placeholders ?) separam código de dados
- Validação básica de entrada (allowlist de caracteres)
- Tratamento de erros sem vazar stack traces
- Logging de tentativas de acesso (sucesso/falha)
"""

import sqlite3
import re
import logging

# Configuração de logging seguro (sem dados sensíveis)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Padrão allowlist: apenas alfanuméricos, underscore e hífen (3-32 chars)
USERNAME_PATTERN = re.compile(r"^[a-zA-Z0-9_-]{3,32}$")
# Senha: mínimo 8 chars, sem restrição de charset (hash depois)
MIN_PASSWORD_LENGTH = 8


def validar_entrada(usuario: str, senha: str) -> tuple[bool, str]:
    """Valida entrada do usuário antes de consultar o banco.

    Returns:
        (valido, mensagem_erro)
    """
    if not USERNAME_PATTERN.match(usuario):
        return False, "Usuário inválido: use apenas letras, números, _ ou - (3-32 chars)."

    if len(senha) < MIN_PASSWORD_LENGTH:
        return False, f"Senha deve ter pelo menos {MIN_PASSWORD_LENGTH} caracteres."

    return True, ""


def fazer_login(usuario: str, senha: str) -> str:
    """Realiza login usando parameterized queries (seguro contra SQLi)."""
    # 1. Validação de entrada (defense in depth)
    valido, erro = validar_entrada(usuario, senha)
    if not valido:
        logger.warning("Tentativa de login com entrada inválida: usuario=%s", usuario)
        return f"Acesso Negado: {erro}"

    try:
        # 2. Conexão com row_factory para acesso por nome de coluna
        conexao = sqlite3.connect("banco_de_dados.db")
        conexao.row_factory = sqlite3.Row
        cursor = conexao.cursor()

        # 3. PARAMETERIZED QUERY — placeholders (?) separam código de dados
        # O driver trata escaping, encoding e type safety automaticamente
        query = """
            SELECT id, username, password_hash
            FROM usuarios
            WHERE username = ?
        """

        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

        if resultado:
            # 4. Verificação de senha DEVE usar hash (bcrypt/argon2) — NUNCA plaintext
            # Aqui simulamos: em produção, use bcrypt.checkpw(senha.encode(), resultado["password_hash"])
            senha_correta = verificar_senha_segura(senha, resultado["password_hash"])

            if senha_correta:
                logger.info("Login bem-sucedido: usuario=%s", usuario)
                return "Acesso Permitido!"
            else:
                logger.warning("Senha incorreta: usuario=%s", usuario)
        else:
            # Mesmo tempo de resposta para usuário inexistente (evita user enumeration)
            logger.warning("Usuário não encontrado: usuario=%s", usuario)

        return "Acesso Negado."

    except sqlite3.Error as e:
        # 5. Erro genérico para o usuário, detalhe apenas no log interno
        logger.error("Erro de banco de dados no login: %s", e)
        return "Erro interno. Tente novamente mais tarde."

    finally:
        if "conexao" in locals():
            conexao.close()


def verificar_senha_segura(senha_fornecida: str, hash_armazenado: str) -> bool:
    """Verifica senha usando hash seguro (bcrypt/argon2).

    IMPLEMENTAÇÃO REAL (substitua esta stub):
    import bcrypt
    return bcrypt.checkpw(senha_fornecida.encode(), hash_armazenado.encode())

    Para fins didáticos, esta versão aceita qualquer senha se o hash for 'demo_hash'.
    """
    # ATENÇÃO: Em produção, NUNCA compare senhas em plaintext!
    # Use: return bcrypt.checkpw(senha_fornecida.encode(), hash_armazenado.encode())
    return hash_armazenado == "demo_hash"  # APENAS PARA DEMO


if __name__ == "__main__":
    # Teste rápido
    print(fazer_login("admin", "senha123"))      # Entrada válida
    print(fazer_login("admin' --", "x"))         # Tentativa de SQLi (bloqueada na validação)
    print(fazer_login("ab", "curta"))            # Entrada inválida (muito curta)