# 05 · Evidências (prova)

**Todas as imagens e logs de prova ficam aqui.** Os README das outras pastas listam quais prints tirar; esta pasta é o destino.

## Onde colocar cada coisa

```
05-evidencias/
├── screenshots/
│   ├── 01-ambiente/        ← topologia, IPs, instalação, agente Active
│   ├── 02-configuracao/    ← ossec.conf, regras, restart
│   ├── 03-simulacao/       ← comandos e resultado do ataque (WindowsVM)
│   ├── 04-deteccao/        ← dashboard, alertas, MITRE
│   └── 06-resposta/        ← active response e bloqueio
└── logs/                   ← logs brutos em texto
```

## Logs brutos (`logs/`)

| Arquivo sugerido | Como obter |
|---|---|
| `alerts-AAAA-MM-DD.json` | `sudo cp /var/ossec/logs/alerts/alerts.json .` no WazuhServer (ou só o trecho do ataque) |
| `ossec-manager.log` | `/var/ossec/logs/ossec.log` no WazuhServer |
| `auth-ubuntu.log` | `/var/log/auth.log` da UbuntuLinux, trecho do ataque |

## Regras para os prints

1. **Formato:** PNG. **Nome:** `NN-descricao-curta.png`, em minúsculas e sem espaços, exatamente como na tabela de cada fase.
2. **Mostre data e hora** sempre que possível, para cruzar o ataque com o alerta.
3. **Mostre o IP/hostname** da máquina no terminal ou na janela, para provar de qual VM veio.
4. **Esconda dados sensíveis:** senha do `admin` do Wazuh, senhas reais, tokens. Borre antes de commitar.
5. Tire o print **inteiro** da janela, não só um recorte pequeno.

## Como referenciar no relatório

```markdown
![Agente ativo](../05-evidencias/screenshots/01-ambiente/08-agentes-active.png)
```

## Checklist de provas

- [ ] 01-ambiente: 5 de 10 enviados
- [ ] 02-configuracao: 3 de 12 enviados
- [ ] 03-simulacao: 6 de 8 enviados
- [ ] 04-deteccao: 10 de 23 enviados
- [ ] 06-resposta: 3 de 8 enviados
- [ ] logs: `alerts-*.json`, `ossec-manager.log`, `auth-ubuntu.log`
