import os
from dotenv import load_dotenv
import credenciais
from netmiko import ConnectHandler
from rich import print

load_dotenv()
cred = credenciais

PE3 = {
    "device_type": "dell_force10",
    "ip": '172.16.14.47',
    "username": cred.USUARIO,
    "password": cred.SENHA
}

# Lista de comandos show
commands = [
    "show lldp remote device all",
    "show vlan",
    "show interface status gigabitethernet 1/0/1",
]

try:
    # Usando o gerenciador de contexto 'with' para abrir e fechar a conexão automaticamente
    with ConnectHandler(**PE3) as pe3_connection:
        for cmd in commands:
            print(f"[bold blue]Executando:[/bold blue] {cmd}")
            # send_command é o método correto para comandos 'show'
            output = pe3_connection.send_command(cmd)
            print(output)
            print("-" * 40)

except Exception as err:
    print(f"[bold red]Erro de conexão ou execução:[/bold red] {err}")
