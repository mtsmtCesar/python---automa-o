from netmiko import ConnectHandler, NetmikoTimeoutException
from paramiko.ssh_exception import SSHException, AuthenticationException
from credenciais import USUARIO, SENHA

IP_LIST = ["172.16.14.47"]

for IP in IP_LIST:
    IP = IP.strip()

switch = {
        "device_type": "dell_force10",
        "ip": IP,
        "username": USUARIO,
        "password": SENHA,
        "secret": SENHA,
        "verbose": True,
        "global_delay_factor": 1
}

net_connect = ConnectHandler(**switch)

net_connect.enable()

output = net_connect.send_command(
    "show running-config",
    read_timeout=60
)

print (output)

net_connect.disconnect()

