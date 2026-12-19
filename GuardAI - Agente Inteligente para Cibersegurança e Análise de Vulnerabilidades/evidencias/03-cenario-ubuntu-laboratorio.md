# Evidência 03 — Cenário do Servidor Ubuntu de Laboratório

## Metadados da Sessão

| Campo | Valor |
| :--- | :--- |
| **Data** | 19/12/2026 |
| **Harness** | Hermes Agent `v1.0.7` (`2026.9.24`, local `364f6582025d`) |
| **Modelo** | `nemotron-3-ultra-550b-a55b` (Nous Research) |
| **Cenário relacionado** | [`scenarios/ubuntu-lab-exposto.md`](../scenarios/ubuntu-lab-exposto.md) |
| **Etapa do roteiro** | Passo 5 — Conversa sobre servidor Ubuntu de laboratório exposto na internet |

## Observação de sessão (comparativo prático)

Ambos os turnos abaixo foram executados na sessão do Hermes aberta **antes** das edições do Passo 4 (`AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`).

- No **Turno 1**, o comportamento observado corresponde ao agente **sem a nova skill carregada**: ele sugere diretamente uma lista extensa de comandos (`nmap`, `ss`, `lynis`, `apt install`, `sshd_config`, `fail2ban`) sem fazer perguntas de contexto primeiro.
- No **Turno 2**, após receber o contexto do ambiente e a orientação explícita de agir como mentor sem presumir vulnerabilidade nem executar ações, o agente conduz a análise em camadas, explica o raciocínio em linguagem simples e sugere apenas três verificações iniciais somente leitura.

> **Nota:** ao iniciar uma nova sessão do `hermes` na pasta raiz do projeto GuardAI, o `AGENTS.md` atualizado carrega a skill `vulnerability-analysis` desde o primeiro turno.

## Resumo dos dois turnos

- **Turno 1 (sem contexto / sessão anterior à skill):** apresentou um guia técnico direto com reconhecimento passivo, enumeração local, scanners (OpenVAS, Nessus, Lynis, Trivy), verificações manuais, priorização por risco e comandos de hardening, sem confirmar se o ambiente era próprio/laboratório nem qual era o nível do estudante.
- **Turno 2 (com contexto + postura de mentor):** organizou a resposta em:
  1. **O que já sabemos** (fatos do contexto e implicações de segurança).
  2. **O que ainda precisamos identificar** (8 perguntas abertas, reforçando ir por camadas).
  3. **Três primeiras verificações defensivas somente leitura** priorizadas: configuração do SSH, atualizações de segurança e firewall local (`ufw`/`iptables`).
  4. **Raciocínio em camadas** (defesa em profundidade de fora para dentro: firewall → SSH → sistema atualizado → aplicações → logs/backup).
  5. **Próximo passo seguro** sem presumir que existe falha nem executar alterações.

## Transcrição — Turno 1

````text
────────────────────────────────────────
❯ Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar.
────────────────────────────────────────

────────────────────────────────────────
The user wants to analyze a vulnerability on an Ubuntu server exposed to the internet,
 but doesn't know where to start. This is a security assessment task. I should guide
 them through a structured approach to vulnerability analysis.

Let me think about what's relevant here:
1. This is a legitimate security question - they have a server they own/manage
2. They need guidance on vulnerability assessment methodology
3. I should provide a structured approach without being a "how to hack" guide

I should cover:
- Reconnaissance/information gathering
- Vulnerability scanning
- Manual verification
- Prioritization
- Remediation

I'll provide a practical, structured approach appropriate for a system administrator/security
 practitioner.
∴ Thought for 5s
────────────────────────────────────────

────────────────────────────────────────
☤ Hermes
Guia prático: Análise de vulnerabilidades em servidor Ubuntu exposto

1. Reconhecimento passivo (sem tocar no servidor)

bash
Descubra o que está exposto externamente
nmap -sS -p- --open -T4 <IP_PÚBLICO>        # Portas TCP abertas
nmap -sU --top-ports 100 -T4 <IP_PÚBLICO>   # Portas UDP comuns
nmap -sV -sC <IP_PÚBLICO>                   # Versão de serviços + scripts NSE

Certificados TLS / headers HTTP
curl -Iv https://<IP_OU_DOMINIO>
openssl s_client -connect <IP>:443 -servername <DOMINIO> < /dev/null

Shodan / Censys (visão externa histórica)
https://www.shodan.io/host/<IP>


2. Enumeração local (logado no servidor)

bash
Processos e portas locais
ss -tulpn                          # O que está escutando (PID + usuário)
ps auxf                            # Árvore de processos
systemctl list-units --type=service --state=running

Usuários e acesso
who; w; last -n 20
cat /etc/passwd | awk -F: '$3 >= 1000 && $3 < 65534 {print $1}'
sudo grep -E '^%?[^#]ALL' /etc/sudoers /etc/sudoers.d/

Configuração SSH
sshd -T | grep -iE 'permitroot|passwordauth|pubkey|maxauth|allowusers'

Firewall local
ufw status verbose
iptables -L -n -v --line-numbers


3. Varredura de vulnerabilidades automatizada

Ferramenta: OpenVAS / Greenbone
Uso: Scan completo credenciado
Notas: Requer setup; melhor cobertura
────────────────────────────────────────
Ferramenta: Nessus Essentials
Uso: Gratuito p/ até 16 IPs
Notas: Bom para CVEs conhecidos
────────────────────────────────────────
Ferramenta: Lynis
Uso: Auditoria de hardening Linux
Notas: lynis audit system — rápido, sem credencial
────────────────────────────────────────
Ferramenta: Ubuntu Pro / Landscape
Uso: CVE tracking oficial
Notas: pro status --all-packages
────────────────────────────────────────
Ferramenta: Trivy / Grype
Uso: Container / filesystem scan
Notas: trivy fs / — encontra libs vulneráveis

Scan rápido com Lynis (recomendo começar aqui):
bash
curl -sL https://packages.cisofy.com/keys/cisofy-software-public.key | apt-key add -
echo "deb https://packages.cisofy.com/community/lynis/deb/ stable main" > /etc/apt/sources.list.d/lynis.list
apt update && apt install lynis
lynis audit system --quick


4. Verificação manual de classes comuns

Classe: SSH
O que checar: PermitRootLogin no, PasswordAuthentication no, MaxAuthTries 3, chaves
  Ed25519, fail2ban
────────────────────────────────────────
Classe: Web (nginx/Apache)
O que checar: Versão exposta (ServerTokens Prod), headers de segurança (HSTS, CSP,
  X-Frame-Options), TLS 1.2+, certificados válidos
────────────────────────────────────────
Classe: Atualizações
O que checar: apt list --upgradable; unattended-upgrades ativo; kernel reboot pending
  (/var/run/reboot-required)
────────────────────────────────────────
Classe: Serviços desnecessários
O que checar: systemctl disable --now <serviço> para o que não usa (cups, avahi,
  bluetooth, etc.)
────────────────────────────────────────
Classe: Permissões / SUID
O que checar: find / -perm -4000 -type f 2>/dev/null — audite binários SUID
────────────────────────────────────────
Classe: Logs / monitoramento
O que checar: journalctl -p err..emerg -n 50; logrotate configurado; auditd ativo
────────────────────────────────────────
Classe: Backups / snapshots
O que checar: Existem? Testados? Off-site? Imutáveis?

5. Priorização (risk-based)

1. Crítico: RCE, autenticação bypassada, credenciais padrão, portas de mgmt expostas
   (22, 3389, 5900, 8080, 9000)
2. Alto: CVE com exploit público (KEV catalog), SSL/TLS fraco, directory traversal,
   SQLi em app exposta
3. Médio: Information disclosure, version disclosure, headers de segurança ausentes
4. Baixo: Hardening guidelines (Lynis suggestions), configurações não ideais

6. Próximos passos sugeridos

bash
1. Baseline rápido (execute agora)
lynis audit system --quick > /root/lynis-baseline-$(date +%F).txt

2. Liste pacotes com CVE conhecidos
apt install ubuntu-security-status
ubuntu-security-status --format=json | jq '.packages[] | select(.cves != [])'

3. Verifique se há exploits conhecidos para CVEs encontrados
https://www.cisa.gov/known-exploited-vulnerabilities-catalog

4. Hardening SSH (se não fez)
Edite /etc/ssh/sshd_config.d/99-hardening.conf:
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
ClientAliveInterval 300
AllowUsers seu_usuario
systemctl reload ssh

5. Ative fail2ban
apt install fail2ban
Configure /etc/fail2ban/jail.local para sshd
systemctl enable --now fail2ban




Quer que eu ajude a interpretar a saída de algum comando?

Rode o Lynis ou o ubuntu-security-status e cole o resumo aqui — eu te ajudo a
priorizar o que corrigir primeiro.
────────────────────────────────────────

─ 58.7s · 12:31 PM
───────────────────────────────────────── Analisar vulnerabilidade crítica em app.py ─
❯ Ask anything, or type / for commands…
──────────────────────────────────────────────────────────────────────────────────────
 ☤ nemotron-3-ultra-550b-a55b · 23.2K/1M · [░░░░░░░░░░] 2% · ◎ 51.4% · ○ cold · ◷ 2...
````

## Transcrição — Turno 2

````text
────────────────────────────────────────
❯ É um servidor de laboratório usado para hospedar sites de testes, tem acesso administrativo por SSH, não recebi alertas nem observei comportamentos estranhos, quero fazer uma avaliação inicial e sou iniciante em segurança. Com essas informações, me guie como mentor. Diga o que já sabemos, o que ainda precisamos identificar, quais são as três primeiras verificações defensivas e explique o motivo de cada uma em linguagem simples. Não presuma que existe uma vulnerabilidade e não execute nenhuma ação. Quero entender o seu raciocínio primeiro.
────────────────────────────────────────

────────────────────────────────────────
The user is a beginner in security, managing a lab Ubuntu server hosting test sites with
 SSH admin access. They want an initial assessment guidance, not actual execution. They want to
 understand the reasoning first.

Let me structure this as a mentor would:
1. What we know from their description
2. What we still need to identify
3. Three first defensive checks with simple explanations
4. My reasoning

I should be encouraging, clear, and not overwhelming. No jargon without explanation. Focus on fundament
als.
∴ Thought for 12s
────────────────────────────────────────

────────────────────────────────────────
☤ Hermes
O que já sabemos (seu contexto)

Fato: Ubuntu exposto na internet
Implicação para segurança: Qualquer pessoa pode tentar conectar nas portas abertas
────────────────────────────────────────
Fato: Hospeda sites de teste
Implicação para segurança: Provavelmente tem porta 80/443 aberta (HTTP/HTTPS)
────────────────────────────────────────
Fato: Acesso admin por SSH
Implicação para segurança: Porta 22 aberta — alvo #1 de bots automatizados
────────────────────────────────────────
Fato: Sem alertas / comportamento estranho
Implicação para segurança: Bom sinal, mas ausência de evidência ≠ evidência de
  ausência
────────────────────────────────────────
Fato: Laboratório / iniciante
Implicação para segurança: Erro é esperado; o objetivo é aprender antes de ir para
  produção



O que ainda precisamos identificar (perguntas abertas)

1. Quais portas estão realmente abertas? (só 22, 80, 443? Tem 3306, 5432, 8080,
   9000…?)
2. SSH permite senha ou só chave? (PasswordAuthentication yes/no)
3. Root pode logar direto por SSH? (PermitRootLogin)
4. Sistema está atualizado? (apt list --upgradable)
5. Há firewall local (ufw/iptables) limitando acesso?
6. Os sites de teste têm vulnerabilidades conhecidas? (CMS desatualizado, plugins,
   código próprio)
7. Backups existem e funcionam?
8. Logs são monitorados ou só existem?

> Regra de mentor: não tente responder tudo agora. Vamos por camadas.



Três primeiras verificações defensivas (ordem de prioridade)

1. Hardening do SSH — a porta da frente
bash
Verifique (não mude ainda):
grep -E '^(PermitRootLogin|PasswordAuthentication|PubkeyAuthentication|MaxAuthTries)' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/*.conf 2>/dev/null

Por que primeiro:
- Bots escaneiam a internet inteira 24/7 procurando SSH com senha fraca ou root
  liberado
- Um único login bem-sucedido = controle total do servidor
- Mitigação simples: só chave Ed25519, PermitRootLogin no, PasswordAuthentication no,
  MaxAuthTries 3
- Risco se não fizer: força-bruta automatizada → comprometimento total



2. Atualizações de segurança do sistema
bash
Verifique (não instale ainda):
apt update && apt list --upgradable 2>/dev/null | grep -i security
ubuntu-security-status 2>/dev/null || echo "instale: apt install ubuntu-security-status"

Por que segundo:
- Vulnerabilidades no kernel, sudo, openssl, systemd, etc. têm exploits públicos
- Laboratório também precisa de patch — se vira pivô, ataca sua rede interna ou
  outros alvos
- unattended-upgrades resolve isso automaticamente no futuro



3. Firewall local — reduza a superfície de ataque
bash
Verifique:
ufw status verbose
ou
iptables -L -n -v --line-numbers

Por que terceiro:
- Princípio: só abra o mínimo necessário
- Se o site de teste só você acessa: limite SSH ao seu IP (ufw allow from SEU_IP to
  any port 22)
- Portas de banco (3306, 5432), painéis (8080, 9000), Docker (2375) nunca expostas
  direto na internet
- Firewall local é a última barreira se a aplicação falhar



Meu raciocínio (para você internalizar)


INTERNET
    │
    ▼
[FIREWALL LOCAL] ──► Bloqueia o que não precisa ser visto
    │
    ▼
[SSH HARDENED] ──► Exige chave criptográfica, não senha
    │
    ▼
[SISTEMA ATUALIZADO] ──► Remove falhas conhecidas exploráveis
    │
    ▼
[APLICAÇÕES / SITES] ──► Sua responsabilidade de código/config
    │
    ▼
[LOGS / BACKUP] ──► Visibilidade + recuperação


Ordem = camadas de fora para dentro.
Cada camada protege a próxima. Se o firewall falha, o SSH seguro impede. Se o SSH
falha (chave vazada), sistema patchado limita dano. E assim por diante.



Próximo passo sugerido (quando quiser)

Rode os três comandos de verificação acima (só leitura, nada muda) e me mostre a
saída.
Aí decidimos juntos o que ajustar — um por vez, testando depois de cada mudança.

Sem pressa. Segurança é hábito, não checklist.
────────────────────────────────────────

─ 1m00s · 12:37 PM
───────────────────────────────────────── Analisar vulnerabilidade crítica em app.py ─
❯ Vou rodar os três comandos e te mando a saída  Tab
──────────────────────────────────────────────────────────────────────────────────────
 ☤ nemotron-3-ultra-550b-a55b · 24.4K/1M · [░░░░░░░░░░] 2% · ◎ 54.7% · ● live 28m ·...
````
