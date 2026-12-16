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
   C:\company-data\payroll.txt   (conteúdo de exemplo: "dados confidenciais")
   ```
2. Abrir o Bloco de Notas **como administrador** e editar `C:\Program Files (x86)\ossec-agent\ossec.conf` (selecionar "Todos os arquivos").
3. Dentro de `<syscheck>`, copiar uma linha `directories realtime` existente e adicionar:
   ```xml
   <directories realtime="yes">C:\company-data</directories>
   ```
4. Reiniciar o serviço **Wazuh** (`services.msc`).

## Linux (UbuntuLinux)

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

Referência: documentação do Wazuh sobre *File integrity monitoring* (opções de monitoramento em tempo real e atributos registrados).

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/02-configuracao/` e `04-deteccao/`)

| Arquivo | O que deve aparecer |
|---|---|
| `02-configuracao/10-fim-config-windows.png` | `ossec.conf` do Windows com a linha da nova pasta em `<syscheck>` |
| `02-configuracao/11-fim-config-linux.png` | `ossec.conf` do Linux com a linha de `/opt/company-data` |
| `04-deteccao/18-fim-windows-alterado.png` | FIM do agente Windows: *Integrity checksum changed* no arquivo |
| `04-deteccao/19-fim-windows-excluido.png` | FIM do agente Windows: *File deleted* |
| `04-deteccao/20-fim-linux-alterado.png` | FIM do agente Linux: *Integrity checksum changed* |
| `04-deteccao/21-fim-linux-excluido.png` | FIM do agente Linux: *File deleted* |
