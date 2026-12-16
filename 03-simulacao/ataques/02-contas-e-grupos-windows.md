# 02 · Contas e grupos no Windows

- **Objetivo:** gerar eventos de gerenciamento de contas (criação, exclusão, habilitação e mudança de grupo).
- **Onde:** WindowsVM `192.168.197.130`, **Prompt de Comando como administrador**.

## Reconhecimento (antes das alterações)

| Comando | O que mostra |
|---|---|
| `whoami` | Nome do computador e usuário atual |
| `ipconfig /all` | Adaptadores de rede, IPv4, gateway, máscara |
| `net user` | Contas locais do host |
| `net localgroup administrators` | Quem está no grupo de administradores |

## Alterações

| Ação | Comando |
|---|---|
| Habilitar a conta Convidado (desabilitada por padrão) | `net user guest /active:yes` |
| Definir senha do Convidado | `net user guest <senha>` |
| Criar usuário | `net user student1 <senha> /add` |
| Adicionar aos administradores | `net localgroup administrators student1 /add` |
| Conferir | `net localgroup administrators` |
| Remover dos administradores | `net localgroup administrators student1 /delete` |
| Excluir usuário | `net user student1 /delete` |

> ⚠️ **Ajuste ao que você executou.** No vídeo de referência a conta Convidado é *habilitada*; no seu lab você pode ter *criado* uma conta de convidado. Edite a tabela com os comandos e nomes **reais** e anote o horário de cada um.

## Teste da regra da conta Guest

Com a regra `100200` carregada: deixe a Guest **desabilitada** (Gerenciamento do computador → Usuários → Guest → Propriedades → "A conta está desativada") e depois **desmarque** essa opção. Isso gera o evento **4722** e o alerta 100200.

## Falhas de login (evento 4625)

No console da WindowsVM, tente entrar com a **senha errada 3 vezes** (a tela de login do próprio Windows). Isso gera 3 eventos 4625.

## Login para gerar o evento 4624

Faça um login interativo pelo console da VM e outro por RDP, para comparar o tipo de logon nos eventos.

## Eventos esperados

| Ação | Event ID (log Security) |
|---|---|
| Conta criada | **4720** |
| Conta excluída | **4726** |
| Membro adicionado a grupo local | **4732** |
| Login bem-sucedido | **4624** |
| Falha de login | **4625** |
| Conta habilitada / senha alterada ou redefinida / membro removido de grupo | 4722 / 4723 e 4724 / 4733 (não mostrados no vídeo; confira no seu lab) |
