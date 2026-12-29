# 04 · Alteração e exclusão de arquivos (FIM)

- **Objetivo:** gerar eventos de integridade de arquivos em uma pasta monitorada em tempo real.
- **Pré-requisito:** FIM configurado em [`02-configuracao/fim-syscheck.md`](../../02-configuracao/fim-syscheck.md).

| Máquina | Pasta | Ação | Evento no Wazuh |
|---|---|---|---|
| WindowsVM | `C:\CompanyData` | Editei `payroll.txt` e salvei | Integrity checksum changed (regra 550) |
| WindowsVM | `C:\CompanyData` | Excluí `payroll.txt` | File deleted (regra 553) |

**Horários (10/12/2026):** editado às **14:59:59** e excluído às **15:00:29**, no agente `Pedro-Windows`. Antes de testar, o painel FIM do agente não tinha eventos no período.

O monitoramento da pasta `/opt/company-data` na UbuntuLinux está configurado, mas não executei o teste lá.
