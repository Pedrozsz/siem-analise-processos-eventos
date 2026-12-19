:: Atividade de laboratorio na WindowsVM em portugues (executar como administrador). Use apenas no seu lab.
net localgroup administradores
net user convidado /active:yes
net user convidado SENHA_DO_LAB
net user stundent1 /add
net localgroup administradores stundent1 /add
net localgroup administradores
net user stundent1 /delete
