# 04 · Alteração e exclusão de arquivos (FIM)

- **Objetivo:** gerar eventos de integridade de arquivos em uma pasta monitorada em tempo real.
- **Pré-requisito:** FIM configurado em [`02-configuracao/fim-syscheck.md`](../../02-configuracao/fim-syscheck.md).

| Máquina | Pasta | Ação | Evento esperado |
|---|---|---|---|
| WindowsVM | `C:\CompanyData` | Editar `payroll.txt` e salvar | Integrity checksum changed |
| WindowsVM | `C:\CompanyData` | Excluir `payroll.txt` | File deleted |
| UbuntuLinux | `/opt/company-data` | `echo 123 >> /opt/company-data/test.txt` | Integrity checksum changed |
| UbuntuLinux | `/opt/company-data` | `sudo rm /opt/company-data/test.txt` | File deleted |

**Executado no lab:** apenas na **WindowsVM** (agente `Pedro-Windows`), com o arquivo `payroll.txt`: editado às **14:59:59** e excluído às **15:00:29** de 10/12/2026. As linhas da UbuntuLinux ficam como referência opcional.

Anote o horário de cada ação. Antes de testar, confirme que o painel FIM do agente não tinha eventos no período.
