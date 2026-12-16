# 01 · Força bruta por SSH

- **Objetivo:** gerar tentativas de login SSH falhas (usuário inexistente) e, depois, um login bem-sucedido.
- **Origem:** WindowsVM `192.168.197.130` (PowerShell)
- **Alvo:** UbuntuLinux `192.168.197.129` (OpenSSH)
- **Ferramenta:** cliente `ssh` nativo do Windows

## Passos

1. Tentar logar com um **usuário que não existe** e errar a senha várias vezes. Após 3 tentativas o SSH encerra com "No more password attempts":
   ```powershell
   ssh usuario_falso@192.168.197.129
   ```
2. Logar com o **usuário real** e a senha correta:
   ```powershell
   ssh <usuario_real>@192.168.197.129
   ```
3. Já dentro da sessão, executar um comando simples (`ip a`) para gerar atividade.

> Se você repetiu o passo 1 várias vezes para simular força bruta, anote **quantas tentativas** e o **horário**.

## O que esperar nos logs da vítima (`/var/log/auth.log` / eventos do Wazuh)

| Situação | Mensagem típica |
|---|---|
| Usuário inexistente | `Connection reset by invalid user usuario_falso ...` |
| Senha errada | `Failed password for invalid user usuario_falso from 192.168.197.130 port ...` |
| Login correto | `Accepted password for <usuario_real> from 192.168.197.130 port ...` |

## Preencher
- Data/hora de início e fim: ____
- Nº de tentativas falhas: ____
- Regras do Wazuh que dispararam (`rule.id`): ____ (ver `04-deteccao/`)
