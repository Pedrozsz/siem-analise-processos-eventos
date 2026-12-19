# 01 · Força bruta por SSH

- **Objetivo:** gerar tentativas de login SSH falhas (usuário inexistente) e, depois, um login bem-sucedido.
- **Origem:** WindowsVM `192.168.197.130` (PowerShell)
- **Alvo:** UbuntuLinux `192.168.197.129` (OpenSSH)
- **Ferramenta:** cliente `ssh` nativo do Windows

## Passos

1. Tentar logar com um **usuário que não existe** e errar a senha várias vezes. Após 3 tentativas o SSH encerra com "No more password attempts":
   ```powershell
   ssh fakeuser@192.168.197.129
   ```
2. Logar com o **usuário real** e a senha correta:
   ```powershell
   ssh <usuario_real>@192.168.197.129
   ```
3. Já dentro da sessão, executar um comando simples (`ip a`) para gerar atividade.

> Se você repetiu o passo 1 várias vezes para simular força bruta, anote **quantas tentativas** e o **horário**.

## Evidência da execução

Realizada em **19/12/2026, por volta das 17:19**, com o usuário inexistente `fakeuser` (3 senhas erradas, seguido de `Permission denied (publickey,password)`):

![SSH com falhas](../../05-evidencias/screenshots/03-simulacao/05-ssh-falhas.png)

Login **bem-sucedido** com o usuário real `ubuntuuser` (19/12/2026). O banner mostra o sistema (Ubuntu 26.04.1 LTS) e `Last login ... from 192.168.197.130`, a WindowsVM:

![SSH com sucesso](../../05-evidencias/screenshots/03-simulacao/06-ssh-login-ok.png)

## Teste da regra de força bruta (100101) e do Active Response

Para disparar a regra `100101`, são necessárias **3 falhas de login SSH em até 120 s** a partir do mesmo IP. Pode ser com o usuário real, errando a senha 3 vezes:

```powershell
ssh <usuario_real>@192.168.197.129    # errar a senha 3 vezes
```

Com o Active Response ativo ([`06-resposta/active-response/`](../../06-resposta/active-response/)), a UbuntuLinux passa a **bloquear** o IP `192.168.197.130`. Para provar, deixe `ping -t 192.168.197.129` rodando em outra janela: ele deve parar de responder.

## O que esperar nos logs da vítima (`/var/log/auth.log` / eventos do Wazuh)

| Situação | Mensagem típica |
|---|---|
| Usuário inexistente | `Connection reset by invalid user fakeuser ...` |
| Senha errada | `Failed password for invalid user fakeuser from 192.168.197.130 port ...` |
| Login correto | `Accepted password for <usuario_real> from 192.168.197.130 port ...` |

## Preencher
- Data/hora de início e fim: ____
- Nº de tentativas falhas: ____
- Regras do Wazuh que dispararam (`rule.id`): ____ (ver `04-deteccao/`)
