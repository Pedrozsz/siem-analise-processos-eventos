# FIM: monitoramento de integridade de arquivos (syscheck)

O FIM faz o Wazuh avisar quando um arquivo em uma pasta monitorada é **alterado, criado ou excluído**. A configuração fica no bloco `<syscheck>` do `ossec.conf` do agente.

## Comportamento padrão
- FIM habilitado (`<disabled>no</disabled>`).
- Varredura completa a cada **12 horas** (`<frequency>43200</frequency>`).
- Algumas pastas já vêm monitoradas, por exemplo a de inicialização do Windows, com `realtime="yes"`.
- `realtime="yes"` faz o agente observar a pasta **em tempo real**, em vez de esperar a varredura.

## Windows (WindowsVM)

1. Criar a pasta e um arquivo de teste (ajuste ao nome que você usou):
   ```
   C:\CompanyData\payroll.txt
   ```
2. Abrir o Bloco de Notas **como administrador** e editar `C:\Program Files (x86)\ossec-agent\ossec.conf` (selecionar "Todos os arquivos").
3. Dentro de `<syscheck>`, copiar uma linha `directories realtime` existente e adicionar:
   ```xml
   <directories realtime="yes">C:\CompanyData</directories>
   ```
4. Reiniciar o serviço **Wazuh** (`services.msc`).

Resultado no lab: a linha da pasta `C:\CompanyData` foi adicionada logo abaixo da pasta `Startup`, que já vem monitorada por padrão.

![ossec.conf com a pasta monitorada](../05-evidencias/screenshots/02-configuracao/10-fim-config-windows.png)

## Linux (UbuntuLinux): opcional

> Parte opcional: registre aqui somente se você também testou o FIM na Ubuntu.

```bash
sudo mkdir /opt/company-data
echo "payroll data" | sudo tee /opt/company-data/test.txt
sudo nano /var/ossec/etc/ossec.conf
```

Dentro de `<syscheck>`:
```xml
<directories realtime="yes">/opt/company-data</directories>
```
Salvar e reiniciar o agente: `sudo systemctl restart wazuh-agent`.

## Teste

| Ação no arquivo | Mensagem esperada no Wazuh |
|---|---|
| Editar o conteúdo (por exemplo, acrescentar `123`) | **Integrity checksum changed** (o hash mudou) |
| Excluir o arquivo | **File deleted** |

Onde ver: **Agents →** (agente) **→ File Integrity Monitoring → Events**. Antes de mexer no arquivo, a lista deve estar vazia no período escolhido. Depois do teste aparece **1 evento por ação**.

**No Discover** (busca `syscheck.path : *` ou `rule.groups: syscheck`), adicione as colunas `agent.name`, `syscheck.path`, `syscheck.event`, `rule.description`, `rule.level` e `rule.id`.

### Resultado no lab (WindowsVM, 10/12/2026)

Arquivo `C:\CompanyData\payroll.txt` (o Wazuh registra o caminho em minúsculas):

| Horário | Evento | Regra | Nível | Descrição |
|---|---|---|---|---|
| 14:59:59 | `modified` | **550** | 7 | Integrity checksum changed |
| 15:00:29 | `deleted` | **553** | 7 | File deleted |

![Eventos de FIM no Discover](../05-evidencias/screenshots/04-deteccao/18-fim-windows-eventos.png)

Referência: documentação do Wazuh sobre *File integrity monitoring* (opções de monitoramento em tempo real e atributos registrados).

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/02-configuracao/` e `04-deteccao/`)

| Arquivo | O que deve aparecer |
|---|---|
| `02-configuracao/11-fim-config-linux.png` *(opcional)* | `ossec.conf` do Linux com a linha de `/opt/company-data` |
| `04-deteccao/20-fim-linux-alterado.png` *(opcional)* | FIM do agente Linux: *Integrity checksum changed* |
| `04-deteccao/21-fim-linux-excluido.png` *(opcional)* | FIM do agente Linux: *File deleted* |
