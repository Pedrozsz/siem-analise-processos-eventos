# 02 · Contas e grupos no Windows

- **Objetivo:** gerar eventos de gerenciamento de contas (habilitar a conta Convidado, criar e excluir um usuário, mudar o grupo de administradores) e de falha de login.
- **Onde:** WindowsVM `192.168.197.130` (agente `Pedro-Windows`), **Prompt de Comando como administrador**.
- **Quando:** 18/12/2026. Falhas de login por volta das **22:18**; contas e grupos entre **22:24 e 22:28** (horário local).

> O Windows do lab está em **português**, então os nomes de grupo e conta são `administradores` e `convidado` (em Windows em inglês seriam `administrators` e `guest`). O usuário de teste foi digitado como **`stundent1`**.

## Comandos executados

| Ação | Comando |
|---|---|
| Listar administradores (antes) | `net localgroup administradores` |
| Habilitar a conta Convidado | `net user convidado /active:yes` |
| Definir senha do Convidado | `net user convidado <senha>` |
| Confirmar que o usuário de teste não existe | `net user stundent1` |
| Criar usuário (sem senha) | `net user stundent1 /add` |
| Adicionar aos administradores | `net localgroup administradores stundent1 /add` |
| Conferir o grupo | `net localgroup administradores` |
| Excluir o usuário | `net user stundent1 /delete` |

Ao excluir a conta, o Windows também a retirou dos grupos, e por isso aparecem eventos 4733 (membro removido de grupo) logo antes do 4726, sem um comando separado de remoção.

## Teste da regra 100200 (conta Convidado)

Para gerar um evento 4722 novo depois de ajustar a regra, desabilite e habilite a conta (PowerShell ou CMD como administrador), em **19/12/2026 às 18:04**:

```
net user convidado /active:no
net user convidado /active:yes
```

![Teste da regra 100200](../../05-evidencias/screenshots/03-simulacao/09-teste-regra-100200.png)

## Falhas de login (evento 4625)

No console da WindowsVM, tentar entrar com a **senha errada 3 vezes**. Gera 3 eventos 4625 (por volta de 22:18).

## Login para gerar o evento 4624

Login interativo pelo console da VM e outro por RDP, para comparar o tipo de logon.

## Eventos observados no Wazuh

| Ação | Event ID (log Security) | Regra nativa (`rule.id`) |
|---|---|---|
| Conta criada | **4720** | 60109 |
| Conta habilitada (Convidado e usuário novo) | **4722** | 60109 (e a **100200**, se for a Guest) |
| Conta alterada (senha, atributos) | **4738** | 60110 |
| Membro adicionado a grupo local | **4732** | 60154 e 60170 |
| Membro removido de grupo local | **4733** | 60154 e 60170 |
| Conta excluída | **4726** | 60111 |
| Falha de login | **4625** | 60122 |

## Evidências

Conta Convidado habilitada, com senha definida (e o grupo de administradores antes das alterações):

![Convidado habilitado](../../05-evidencias/screenshots/03-simulacao/02-guest-habilitado.png)

Criação do usuário de teste:

![Criar usuário](../../05-evidencias/screenshots/03-simulacao/03-criar-usuario.png)

Inclusão no grupo de administradores, conferência e exclusão do usuário:

![Administradores e exclusão](../../05-evidencias/screenshots/03-simulacao/04-admin-e-exclusao.png)
