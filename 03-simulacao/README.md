# 03 · Simulação do ataque

Atividade que gerei **a partir da WindowsVM (192.168.197.130)**: contra ela mesma (contas e grupos) e contra a **UbuntuLinux (192.168.197.129)** por SSH, para produzir os eventos que o Wazuh deve registrar.

| Arquivo | Conteúdo | Data |
|---|---|---|
| [`ataques/01-forca-bruta-ssh.md`](ataques/01-forca-bruta-ssh.md) | Tentativas de SSH (usuário falso e senha errada), login real e disparo do Active Response | 10/12, 16/12, 19/12 e 27/12 |
| [`ataques/02-contas-e-grupos-windows.md`](ataques/02-contas-e-grupos-windows.md) | Falhas de logon, criar e excluir contas, grupo de administradores, conta Convidado | 18/12 e 19/12 |
| [`ataques/04-fim-arquivos.md`](ataques/04-fim-arquivos.md) | Alterar e excluir arquivo em pasta monitorada (FIM) | 10/12 |
| [`scripts/atividade-windows.cmd`](scripts/atividade-windows.cmd) | Os comandos de contas e grupos em arquivo, para repetir o teste | |

Anotei o horário de cada ação, porque sem isso fica difícil achar o evento certo depois.
