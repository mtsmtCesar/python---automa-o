import os
from dotenv import load_dotenv
import credenciais
from netmiko import ConnectHandler
from rich import print

#Carrega as variáveis definidas no .env
load_dotenv()

cred = credenciais

#dict com os dados do device para acesso
PE3 = {
    "device_type": "dell_force10",
    "host": 'SWA-ADM-3A-R10:22',
    "username": cred.USUARIO,
    "password": cred.SENHA 
}

pe3_connection = None

try:
    pe3_connection = ConnectHandler(**PE3)
    print(pe3_connection.send_command('show version'))
    pe3_connection.disconnect()

except Exception as err:
    print(err)