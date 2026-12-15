# Wordlists do Laboratório

Esta pasta contém listas simples e enxutas criadas especificamente para validar os cenários de ataque em ambiente controlado (Metasploitable 2 / DVWA) de forma rápida e reprodutível.

## Arquivos Disponíveis

| Arquivo | Finalidade | Cenário Associado |
| :--- | :--- | :--- |
| [`users.txt`](./users.txt) | Nomes de usuários comuns e contas padrão de laboratório | FTP (Medusa/Hydra) e DVWA |
| [`passwords.txt`](./passwords.txt) | Senhas fracas/comuns e credenciais padrão de laboratório | FTP (Medusa/Hydra) e DVWA |
| [`smb_users.txt`](./smb_users.txt) | Lista base de usuários para ataque de *Password Spraying* (atualize com os usuários enumerados via `enum4linux`) | SMB (`smbnt` / `nxc`) |
