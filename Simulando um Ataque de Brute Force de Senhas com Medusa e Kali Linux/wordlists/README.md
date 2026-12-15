# Wordlists do Laboratório

Esta pasta contém listas simples e enxutas criadas especificamente para validar os cenários de ataque em ambiente controlado (Metasploitable 2 / DVWA) de forma rápida e reprodutível.

## Arquivos Disponíveis

| Arquivo | Finalidade | Cenário Associado |
| :--- | :--- | :--- |
| [`users.txt`](./users.txt) | Nomes de usuários comuns e contas padrão de laboratório | FTP (Medusa/Hydra) e DVWA |
| [`passwords.txt`](./passwords.txt) | Senhas fracas/comuns e credenciais padrão de laboratório | FTP (Medusa/Hydra) e DVWA |
| [`smb_users.txt`](./smb_users.txt) | Lista base de usuários para ataque de *Password Spraying* (atualize com os usuários enumerados via `enum4linux`) | SMB (`smbnt` / `nxc`) |

> [!TIP]
> Antes de usar `smb_users.txt` no Medusa ou NetExec, remova a primeira linha de comentário (`# ...`) ou gere o arquivo limpo diretamente da enumeração com:
> ```bash
> enum4linux -U <IP_ALVO> | grep "user:\[" | cut -d"[" -f2 | cut -d"]" -f1 > wordlists/smb_users.txt
> ```

## Wordlists Nativas do Kali Linux (Opcional)

Caso queira expandir os testes no laboratório, o Kali Linux traz wordlists prontas em `/usr/share/wordlists/` e `/usr/share/seclists/` (se o pacote `seclists` estiver instalado):

- `/usr/share/wordlists/rockyou.txt` (descompacte antes com `sudo gzip -d /usr/share/wordlists/rockyou.txt.gz`)
- `/usr/share/wordlists/metasploit/unix_users.txt`
- `/usr/share/wordlists/metasploit/unix_passwords.txt`
- `/usr/share/seclists/Passwords/Common-Credentials/10-million-password-list-top-100.txt`

## Gerando Wordlists Customizadas

Para gerar listas personalizadas com base em padrões observados durante o reconhecimento, você pode utilizar ferramentas nativas do Kali como `crunch` ou `cewl`:

```bash
# Exemplo com crunch (combinações de 4 dígitos numéricos)
crunch 4 4 0123456789 -o wordlists/pins_4digitos.txt

# Exemplo com cewl (extrair palavras de uma página web local do laboratório)
cewl http://<IP_ALVO>/dvwa/ -m 5 -w wordlists/dvwa_words.txt
```
