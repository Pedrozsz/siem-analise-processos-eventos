:: Atividade de laboratório na WindowsVM (executar como administrador). Use apenas no seu lab.
whoami
ipconfig /all
net user
net localgroup administrators
net user guest /active:yes
net user student1 SenhaLab#123 /add
net localgroup administrators student1 /add
net localgroup administrators
net localgroup administrators student1 /delete
net user student1 /delete
