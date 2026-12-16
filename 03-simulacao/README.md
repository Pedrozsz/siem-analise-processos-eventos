# 03 · Simulação do ataque

Ataque executado **da WindowsVM (192.168.197.130) contra a UbuntuLinux (192.168.197.129)**, para gerar eventos que o Wazuh deve detectar.

| Subpasta | Guarde aqui |
|---|---|
| `ataques/` | Descrição de cada ataque: objetivo, ferramenta, comando, horário |
| `scripts/` | Scripts usados (wordlists pequenas, comandos em lote) |

## Modelo para cada ataque (copie em `ataques/NN-nome.md`)

```
## Nome do ataque
- Objetivo:
- Origem: WindowsVM 192.168.197.130
- Alvo: UbuntuLinux 192.168.197.129
- Ferramenta:
- Comando executado:
- Data/hora (para cruzar com os alertas):
- Resultado esperado no Wazuh:
```

> ⚠️ **A confirmar com os vídeos de referência:** qual(is) ataque(s) foram usados. O anotar da **hora exata** é essencial para achar os alertas depois.

## 📸 Prints necessários (salvar em `05-evidencias/screenshots/03-simulacao/`)

| Arquivo | O que deve aparecer | VM |
|---|---|---|
| `01-comando-ataque.png` | Terminal da WindowsVM com o comando do ataque, **com o relógio/data visível** | WindowsVM |
| `02-ataque-em-execucao.png` | Saída durante a execução | WindowsVM |
| `03-resultado-ataque.png` | Resultado final (sucesso, falha, credencial encontrada) | WindowsVM |
| `04-log-na-vitima.png` | Evidência na vítima, por exemplo `sudo tail /var/log/auth.log` | UbuntuLinux |
