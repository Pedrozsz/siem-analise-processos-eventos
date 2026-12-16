# 06 · Resposta

Ações tomadas ou automatizadas depois da detecção.

| Subpasta | Guarde aqui |
|---|---|
| `active-response/` | Configuração do Active Response (bloqueio automático do IP atacante, por exemplo) e testes |

## O que documentar
1. Qual ação foi configurada (ex.: bloquear `192.168.197.130` com `firewall-drop`) e por quanto tempo.
2. Prova de que a ação disparou e de que o ataque deixou de funcionar.
3. Recomendações de mitigação (senhas fortes, bloqueio de root via SSH, fail2ban, etc.).

> ⚠️ **A confirmar com os vídeos de referência:** se o projeto inclui Active Response.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/06-resposta/`)

| Arquivo | O que deve aparecer |
|---|---|
| `01-config-active-response.png` | Bloco `<active-response>` no `ossec.conf` do servidor |
| `02-alerta-resposta.png` | Alerta do Wazuh indicando a execução da ação |
| `03-ip-bloqueado.png` | Regra de bloqueio na vítima (por exemplo `sudo iptables -L`) |
| `04-ataque-bloqueado.png` | Nova tentativa do ataque falhando na WindowsVM |
