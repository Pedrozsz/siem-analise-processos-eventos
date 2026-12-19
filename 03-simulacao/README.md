# 03 · Simulação do ataque

Atividade gerada **da WindowsVM (192.168.197.130)**, contra ela mesma (contas e grupos) e contra a **UbuntuLinux (192.168.197.129)** (SSH), para produzir os eventos que o Wazuh deve registrar.

| Arquivo | Conteúdo |
|---|---|
| [`ataques/01-forca-bruta-ssh.md`](ataques/01-forca-bruta-ssh.md) | Tentativas de SSH com usuário falso e depois login real |
| [`ataques/02-contas-e-grupos-windows.md`](ataques/02-contas-e-grupos-windows.md) | Criar/excluir contas e alterar o grupo de administradores |
| [`ataques/03-atividade-pos-login-linux.md`](ataques/03-atividade-pos-login-linux.md) | Comandos executados após o login SSH |
| [`ataques/04-fim-arquivos.md`](ataques/04-fim-arquivos.md) | Alterar e excluir arquivos em pasta monitorada (Windows e Linux) |
| [`scripts/`](scripts/) | Os mesmos comandos em arquivos, para repetir o teste |

**Anote o horário de cada ação.** Sem isso fica difícil achar o evento certo depois.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/03-simulacao/`)

| Arquivo | O que deve aparecer | VM |
|---|---|---|
| `01-reconhecimento-windows.png` | `whoami`, `ipconfig /all`, `net user`, `net localgroup administrators` | WindowsVM |
| `05-ssh-falhas.png` | PowerShell com `ssh` para o usuário falso, senhas erradas e "No more password attempts" | WindowsVM |
| `06-ssh-login-ok.png` | Login SSH com o usuário real e `ip a` | WindowsVM |
| `08-falhas-login-windows.png` | Tela de login do Windows com a senha errada (3 tentativas) | WindowsVM |
| `07-comandos-pos-login.png` | `whoami`, `cat /etc/passwd`, cópia para `/tmp/loot.txt` e `ls -la /tmp` | UbuntuLinux |
