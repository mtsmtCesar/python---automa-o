from netmiko import ConnectHandler
from netmiko import NetmikoTimeoutException
from paramiko.ssh_exception import SSHException
from paramiko.ssh_exception import AuthenticationException
import datetime
import re
import os
import shutil
import telnetlib

TNOW = datetime.datetime.now().replace(microsecond=0)
IP_LIST = ['172.16.14.47']  #open('ip_SSH')
TNOW = TNOW.strftime("%d-%m-%y-%Hh%Mm%Ss")


# Passando comando ao Switch 3com via Telnet:
HOST = "localhost"
user = "CIMatsumoto"
password = "M@t19u13o20o"

'''ip_miniswitches = open('miniswitches_ip')

for ip in ip_miniswitches:
    ip = ip.strip()
    print("Salvando Config do MiniSwitch " + (ip))
    HOST = ip

    try:
        tn = telnetlib.Telnet(HOST)
    except:
        print("Falha ao Salvar Config, talvez o IP não exista!!!\n")
        continue
    else:
        print("Config salvo com sucesso!!!\n")

    tn.read_until(b"Username:")
    tn.write(user.encode('ascii') + b"\n")
    if password:
        tn.read_until(b"Password:")
        tn.write(password.encode('ascii') + b"\n")

    tn.write(b"tftp 172.21.13.112 put flash:/3cosmoscfg.cfg\n")
    tn.write(b"quit\n")
    tn.write(b"quit\n")

    strteste = tn.read_all().decode('ascii')
    linhas = strteste.split('>')
    texto = re.sub('\r\n<', "", linhas[0])

    if os.path.exists('C:/Users/CIMatsumoto/Desktop/TFTP' + str(texto) + '.cfg'):
        os.remove('C:/Users/CIMatsumoto/Desktop/TFTP' + str(texto) + '.cfg')
        os.rename('C:/Users/CIMatsumoto/Desktop/TFTP/3comoscfg.cfg', 
                'C:/Users/CIMatsumoto/Desktop/TFTP/' + str(texto) + '.cfg')
    elif os.path.exists("C:/Users/CIMatsumoto/Desktop/TFTP/3comoscfg.cfg"):
        os.rename('C:/Users/CIMatsumoto/Desktop/TFTP/3comoscfg.cfg', 
                'C:/Users/CIMatsumoto/Desktop/TFTP/' + str(texto) + '.cfg')'''
        

# Passando comando ao Switch Dell via SSH:
for IP in IP_LIST:
    print ('\n **** Conecting to the Switch ' + IP.strip() + '****\n')
    RTR = {
        'device_type': 'dell_force10',
        'ip': IP,
        'username': credenciais.USUARIO,
        'secret': credenciais.SENHA,
        'password': credenciais.SENHA,
        'verbose': 'True',
        'global_delay_factor': 0 
    }

    try:
        net_connect = ConnectHandler(**RTR)
    except NetmikoTimeoutException:
        print ('Switch de acesso não disponível.')
        continue
    except AuthenticationException:
        print ('Falha ao Autenticar.')
        RTR2 = {
            'device_type': 'dell_force10',
            'ip': IP,
            'username': credenciais.SW_ADMIN_USER,
            'secret': credenciais.SW_ADMIN_PASS,
            'password': credenciais.SW_ADMIN_PASS,
            'verbose': 'True',
            'global_delay_factor': 0 
        }
        net_connect = ConnectHandler(**RTR2)
    except SSHException:
        print ('Certifique-se que o SSH esteja ativado no dispositivo.')
        continue
    print ('Iniciando backup.')
    net_connect.enable()
    teste = net_connect.send_command_timing('\nshow hosts\n')
    if (teste.split('\n')[2] != 'Default domain is not set'):
        nome = teste.split('\n')
        texto = resub('Host name: ', "", nome[1])
    else:
        nome = teste.split('#')
        texto = re.sub('\r\n', "", nome[0])
    print (texto)
    output = net_connect.send_command_timing('show running-config tftp://172.21.13.112/' +str(texto.rstrip('#')) + '.cfg')
    output = net_connect.send_command_timing('y')
    IP=IP.strip()
    print(output)

# Caminho da pasta de origem e destino
origem = 'C:/Users/CIMatsumoto/Desktop/TFTP'
destino = 'C:/Users/CIMatsumoto/Desktop/Bbackup_' +str(TNOW)

##verifica se o diretório de destino existe, caso contrário, cria:
if not os.path.exists(destino):
    os.makedirs(destino)

# Lista todos os arquivos na pasta de origem
arquivos = os.listdir(origem)

#Copia cada arquivo de origem ao destino
for arquivo in arquivos:
    caminho_origem = os.path.join(origem, arquivo)
    caminho_destino = os.path.join(destino, arquivo)

    #verifica se é um arquivo (evitar copiar subdiretórios)
    if os.path.isfile(caminho_origem):
        shutil.copy(caminho_origem, caminho_destino)

print("Arquivos copiados com sucesso")




