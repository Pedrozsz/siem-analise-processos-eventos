# 06 · Resposta

Ações automatizadas pelo Wazuh depois da detecção.

| Pasta | Conteúdo |
|---|---|
| [`active-response/`](active-response/) | Bloqueio automático do IP atacante (`firewall-drop`) após 3 falhas de SSH: configuração, teste e como desfazer |

Resumo: a regra personalizada **100101** detecta força bruta por SSH e o **Active Response** executa `firewall-drop` na UbuntuLinux, bloqueando `192.168.197.130`.

Os prints necessários estão na tabela do fim de [`active-response/README.md`](active-response/README.md) (salvar em `05-evidencias/screenshots/06-resposta/`).
