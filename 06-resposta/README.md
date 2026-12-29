# 06 · Resposta

Ações automáticas do Wazuh depois da detecção.

| Pasta | Conteúdo |
|---|---|
| [`active-response/`](active-response/) | Bloqueio automático do IP atacante (`firewall-drop`) após 3 falhas de SSH: configuração, teste, resultado e como desfazer |

Resumo: a regra **100101** detecta a força bruta por SSH e o **Active Response** executa `firewall-drop` na UbuntuLinux, bloqueando `192.168.197.130`. Funcionou nos testes de 16/12, 19/12 e 27/12 de 2026.
