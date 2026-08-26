import os
from dotenv import load_dotenv
import credenciais
from netmiko import ConnectHandler
from rich import print

load_dotenv()

PE3 = {
    "device_type": "dell_force10",
    "ip": '172.16.14.47',
    "username": credenciais.USUARIO,
    "password": credenciais.SENHA 
}

try:
    pe3_connection = ConnectHandler(**PE3)

    results = pe3_connection.send_command('show running config interface')

    ttp_template = """
    interface {{ interface }}
    ipv4 address {{ ip }} {{ mask }}
    description {{ description }}
    """

    parser = ttp(data=results, template=ttp_template())
    parser.parse()

    print(parser.result(format='json')[0])

    pe3_connection.disconnect()

except Exception as err:
    print(err)