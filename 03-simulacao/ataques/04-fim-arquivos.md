# 04 · Alteração e exclusão de arquivos (FIM)

- **Objetivo:** gerar eventos de integridade de arquivos em uma pasta monitorada em tempo real.
- **Pré-requisito:** FIM configurado em [`02-configuracao/fim-syscheck.md`](../../02-configuracao/fim-syscheck.md).

| Máquina | Pasta | Ação | Evento esperado |
|---|---|---|---|
| WindowsVM | `C:\company-data` | Editar `payroll.txt` e salvar | Integrity checksum changed |
| WindowsVM | `C:\company-data` | Excluir `payroll.txt` | File deleted |
| UbuntuLinux | `/opt/company-data` | `echo 123 >> /opt/company-data/test.txt` | Integrity checksum changed |
| UbuntuLinux | `/opt/company-data` | `sudo rm /opt/company-data/test.txt` | File deleted |

Anote o horário de cada ação. Antes de testar, confirme que o painel FIM do agente não tinha eventos no período.
