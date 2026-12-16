# 03 · Atividade após o login SSH na vítima

Depois de autenticar por SSH na UbuntuLinux, comandos executados na sessão:

```bash
whoami
cat /etc/passwd
cat /etc/passwd > /tmp/loot.txt
cd /tmp && ls -la
```

- `cat /etc/passwd` lista as contas do sistema (reconhecimento).
- A cópia para `/tmp/loot.txt` simula a **coleta de dados** para extração (nome de arquivo fictício, só para gerar o evento).

Esses comandos são capturados pelo **Sysmon for Linux** (criação de processo, `CommandLine`, diretório atual, usuário e `TerminalSessionId`) e enviados ao Wazuh.

## Preencher
- Horário de início/fim da sessão: ____
