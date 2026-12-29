# 01 · Força bruta por SSH

- **Objetivo:** gerar tentativas de login SSH falhas, um login bem-sucedido e, por fim, disparar a regra 100101 e o Active Response.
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
   ssh ubuntuuser@192.168.197.129
   ```
3. Já dentro da sessão, executar um comando simples (`ip a`) para gerar atividade.

> Repeti o passo 1 em mais de um dia (10/12 e 19/12) para ter eventos em momentos diferentes.

## Evidência da execução

Realizada em **19/12/2026, por volta das 17:19**, com o usuário inexistente `fakeuser` (3 senhas erradas, seguido de `Permission denied (publickey,password)`):

![SSH com falhas](../../05-evidencias/screenshots/03-simulacao/05-ssh-falhas.png)

Login **bem-sucedido** com o usuário real `ubuntuuser` (19/12/2026). O banner mostra o sistema (Ubuntu 26.04.1 LTS) e `Last login ... from 192.168.197.130`, a WindowsVM:

![SSH com sucesso](../../05-evidencias/screenshots/03-simulacao/06-ssh-login-ok.png)

## Teste da regra de força bruta (100101) e do Active Response

Para disparar a regra `100101`, são necessárias **3 falhas de login SSH em até 120 s** a partir do mesmo IP, e a regra conta a falha de autenticação **5760**. Isso exige um **usuário que existe**: com `fakeuser` (inexistente) o Wazuh gera a regra `5710`, que a 100101 não conta. Então o teste é com o usuário real, errando a senha 3 vezes:

```powershell
ssh ubuntuuser@192.168.197.129    # errar a senha 3 vezes
```

Com o Active Response ativo ([`06-resposta/active-response/`](../../06-resposta/active-response/)), a UbuntuLinux **bloqueia** o IP `192.168.197.130`.

**Resultado em 27/12/2026:** falhas às 16:14:34 e 16:14:38 (regra 5760), alerta 100101 às 16:14:42 e bloqueio (regra 651) às 16:14:44. Os prints estão em [`06-resposta/`](../../06-resposta/active-response/README.md).

## O que aparece nos logs da vítima

| Situação | Mensagem típica | Regra do Wazuh |
|---|---|---|
| Senha errada, usuário inexistente | `Failed password for invalid user fakeuser from 192.168.197.130 port ...` | 5710 |
| Senha errada, usuário existente | `Failed password for ubuntuuser from 192.168.197.130 port ...` | 5760 |
| Login correto | `Accepted password for ubuntuuser from 192.168.197.130 port ...` | 5715 |
| 3 falhas (5760) em 120 s do mesmo IP | (regra de correlação) | **100101** |

No Ubuntu recente esses logs ficam no journal (`sudo journalctl -u ssh`), e o `/var/log/auth.log` fica vazio.
