# Guia de Evidências (Capturas de Tela)

Esta pasta armazena as capturas de tela referenciadas no [`README.md`](../README.md).
Salvar os arquivos com os nomes exatos abaixo faz com que todas as imagens apareçam automaticamente quando você descomentar ou manter os links no `README.md`.

## Lista de Prints Recomendados

| # | Nome do Arquivo | O que capturar no print | Status |
| :---: | :--- | :--- | :---: |
| 01 | `01-ambiente-rede.png` | Configuração *Host-Only* no VirtualBox ou saída de `ip a` + `ping` entre Kali e Metasploitable 2 | `[x]` |
| 02 | `02-nmap-reconhecimento.png` | Resultado do Nmap mostrando as portas `21`, `80`, `139` e `445` abertas com versões | `[x]` |
| 03 | `03-ftp-medusa.png` | Execução do Medusa no serviço FTP destacando a credencial válida encontrada | `[ ]` |
| 04 | `04-ftp-validacao.png` | Login manual bem-sucedido via cliente FTP (`ftp <IP_ALVO>`) listando diretórios | `[ ]` |
| 05 | `05-dvwa-inspecao.png` | Tela do DVWA (nível *Low*) e inspeção dos parâmetros/cookies no DevTools | `[ ]` |
| 06 | `06-dvwa-medusa.png` | Execução do Medusa (ou comparativo) contra o formulário do DVWA com credencial identificada | `[ ]` |
| 07 | `07-dvwa-validacao.png` | Acesso autenticado confirmado no navegador do DVWA | `[ ]` |
| 08 | `08-smb-enumeracao.png` | Resultado da enumeração de usuários SMB (`enum4linux` / `enum4linux-ng`) | `[ ]` |
| 09 | `09-smb-spraying.png` | Execução do *Password Spraying* em SMB (Medusa e/ou NetExec) | `[ ]` |
| 10 | `10-smb-validacao.png` | Validação de acesso SMB listando compartilhamentos com a conta encontrada | `[ ]` |

## Boas Práticas para Prints de Portfólio

- **Legibilidade:** aumente levemente a fonte do terminal antes de capturar para que o texto fique nítido no GitHub (incluindo telas menores).
- **Foco na evidência:** recorte apenas a janela relevante (terminal ou navegador), evitando mostrar a área de trabalho inteira.
- **Privacidade:** evite expor dados pessoais, nomes de usuário reais do seu PC host ou IPs da sua rede doméstica real — mostre apenas a rede isolada *Host-Only*.
- **Formato:** prefira `.png` para textos de terminal (evita artefatos de compressão comuns em `.jpg`).
