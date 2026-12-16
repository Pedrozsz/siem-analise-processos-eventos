# 02 · Configuração

Ajustes feitos para que o Wazuh capture o que o ataque produz na vítima.

| Subpasta | Guarde aqui |
|---|---|
| `agentes/` | Cópia do `ossec.conf` do agente (UbuntuLinux), sem dados sensíveis |
| `regras-customizadas/` | Regras próprias (`local_rules.xml`) |
| `decoders/` | Decoders próprios (`local_decoder.xml`), se houver |

## Arquivos relevantes no Wazuh

| Arquivo | Onde | Função |
|---|---|---|
| `/var/ossec/etc/ossec.conf` | servidor e agente | Configuração principal |
| `/var/ossec/etc/rules/local_rules.xml` | servidor | Regras customizadas |
| `/var/ossec/etc/decoders/local_decoder.xml` | servidor | Decoders customizados |

Após alterar regras no servidor: `sudo systemctl restart wazuh-manager`.

## O que documentar

1. Quais logs o agente monitora (por exemplo `/var/log/auth.log` para SSH).
2. Se usou FIM (monitoramento de integridade de arquivos) e quais pastas.
3. Qualquer regra ou decoder criado, com explicação do porquê.

> ⚠️ **A confirmar com os vídeos de referência:** configurações específicas usadas no projeto.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/02-configuracao/`)

| Arquivo | O que deve aparecer |
|---|---|
| `01-ossec-conf-agente.png` | Trecho do `ossec.conf` do agente com a configuração alterada |
| `02-regra-customizada.png` | Conteúdo do `local_rules.xml` (se criou regra) |
| `03-restart-manager.png` | Reinício do manager sem erros |
