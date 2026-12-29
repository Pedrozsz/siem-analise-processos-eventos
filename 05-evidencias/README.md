# 05 · Evidências

Todos os prints do projeto ficam em `screenshots/`, numa subpasta por fase. Esta página é o índice: o que cada imagem prova e onde ela é usada.

```
05-evidencias/screenshots/
├── 01-ambiente/
├── 02-configuracao/
├── 03-simulacao/
├── 04-deteccao/
└── 06-resposta/
```

## 01 · Ambiente

| Arquivo | O que prova |
|---|---|
| `01-topologia.png` | Diagrama das 3 VMs, IPs e papéis (gerado por [`gerar_topologia.py`](../01-ambiente/topologia/gerar_topologia.py)) |
| `02a-ip-ubuntu.png` | IP da UbuntuLinux (`192.168.197.129`) |
| `02b-ip-windows.png` | IP da WindowsVM (`192.168.197.130`) |
| `02c-ip-wazuh-server.png` | IP do WazuhServer (`192.168.197.128`) |
| `08-agentes-active.png` | Os dois agentes **Active** no dashboard |

## 02 · Configuração

| Arquivo | O que prova |
|---|---|
| `05-discover-sysmon-windows.png` | Eventos do Sysmon (ID 1, criação de processo) da WindowsVM chegando ao Wazuh |
| `10-fim-config-windows.png` | `ossec.conf` com `C:\CompanyData` monitorada em tempo real |
| `12-regras-customizadas-dashboard.png` | Regras personalizadas carregadas no dashboard (a descrição da 100200 foi renomeada depois deste print) |

## 03 · Simulação

| Arquivo | O que prova |
|---|---|
| `02-guest-habilitado.png` | Conta Convidado habilitada na WindowsVM |
| `03-criar-usuario.png` | Criação do usuário de teste |
| `04-admin-e-exclusao.png` | Inclusão no grupo de administradores e exclusão do usuário |
| `05-ssh-falhas.png` | Tentativas de SSH com senha errada (usuário `fakeuser`) |
| `06-ssh-login-ok.png` | Login SSH bem-sucedido como `ubuntuuser` |
| `09-teste-regra-100200.png` | Comandos que habilitam o Convidado para testar a regra 100200 |

## 04 · Detecção

| Arquivo | O que prova |
|---|---|
| `02-tabela-eventos-contas-grupos.png` | Eventos 4720, 4722, 4726, 4732, 4733 e 4738 e as regras nativas |
| `05b-falhas-login-4625.png` | Três falhas de logon no Windows (4625, regra 60122) |
| `07-ssh-failed-password.png` | `Failed password for invalid user fakeuser` (regra 5710) |
| `08-ssh-accepted-password.png` | Login SSH bem-sucedido (regra 5715) |
| `12-alertas-regras-custom.png` | Regra 100200 disparando em 19/12 às 18:04:16 |
| `14-painel-failed-logon.png` | Painel 1 do dashboard: falhas de logon |
| `15-painel-account-changes.png` | Painel 2: mudanças de conta ao longo do tempo |
| `16-painel-ssh-tabela.png` | Painel 3: falhas de SSH no Linux |
| `18-fim-windows-eventos.png` | FIM: arquivo modificado (550) e excluído (553) |
| `22-alerta-100101.png` | Regra 100101 (força bruta) disparando em 16/12 |

## 06 · Resposta

| Arquivo | O que prova |
|---|---|
| `01-ossec-conf-active-response.png` | Bloco `<active-response>` no `ossec.conf` do servidor |
| `05-alerta-100101-e-bloqueio.png` | Alertas 100101 e 651 (*Host Blocked by firewall-drop*) para `192.168.197.130` |
| `06-iptables-drop.png` | `iptables` com `DROP` do IP atacante e a remoção manual do bloqueio |

## Padrão que usei nos prints

- PNG, nome `NN-descricao-curta.png`, sem espaços.
- Data e hora visíveis sempre que possível, para cruzar o ataque com o alerta.
- Senha do `admin` do Wazuh e outros segredos nunca entram no repositório.
- A numeração das imagens segue a ordem em que planejei as evidências; por isso há saltos (por exemplo, `08` depois de `06`).
