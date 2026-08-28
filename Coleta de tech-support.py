import datetime
import os
from netmiko import ConnectHandler, NetmikoTimeoutException
from paramiko.ssh_exception import AuthenticationException, SSHException

import credenciais

# Timestamp formatado
TNOW = datetime.datetime.now().strftime("%d-%m-%y-%Hh%Mm%Ss")
IP_LIST = ['172.16.14.47']  # Pode ler de um arquivo 'ip_SSH' no futuro

# Pasta de destino dos arquivos
PASTA_DESTINO = r"C:\Users\CIMatsumoto\Desktop\TFTP"
os.makedirs(PASTA_DESTINO, exist_ok=True)

for IP in IP_LIST:
    IP = IP.strip()
    print(f"\n**** Conectando ao Switch {IP} ****\n")

    # Estrutura base de conexão
    # DICA: Se for Dell OS10, altere 'dell_force10' para 'dell_os10'
    # DICA: Se for Dell N-Series / PowerConnect, altere para 'dell_powerconnect'
    RTR = {
        'device_type': 'dell_force10',
        'ip': IP,
        'username': credenciais.USUARIO,
        'password': credenciais.SENHA,
        'secret': credenciais.SENHA,
        'verbose': True,
        'global_delay_factor': 2,        # Dá tempo para o switch responder
        'fast_cli': False,               # Trata bem banners longos
        'session_log': 'netmiko_session.log' # Cria um log do terminal para diagnóstico
    }

    net_connect = None

    # 1ª Tentativa de conexão
    try:
        net_connect = ConnectHandler(**RTR)
    except NetmikoTimeoutException:
        print(f"Switch {IP} indisponível (Timeout).")
        continue
    except SSHException:
        print(f"Certifique-se que o SSH esteja ativado no dispositivo {IP}.")
        continue
    except AuthenticationException:
        print(f"Falha ao Autenticar com credenciais padrão em {IP}. Tentando fallback...")
        
        # 2ª Tentativa de conexão (Fallback)
        RTR2 = RTR.copy()
        RTR2['username'] = credenciais.SW_ADMIN_USER
        RTR2['password'] = credenciais.SW_ADMIN_PASS
        RTR2['secret'] = credenciais.SW_ADMIN_PASS
        
        try:
            net_connect = ConnectHandler(**RTR2)
        except Exception as e:
            print(f"Falha ao autenticar no fallback para {IP}: {e}")
            continue

    # Se a conexão não foi estabelecida em nenhuma das tentativas, pula
    if not net_connect:
        continue

    # --- BLOCO DE EXECUÇÃO DENTRO DO LOOP ---
    try:
        # Envia uma quebra de linha para destravar qualquer banner pendente
        net_connect.write_channel("\n")
        
        # Entra no modo privilegiado (enable) se necessário
        net_connect.enable()
        
        # Desativa a paginação (--More--) para a coleta não travar no meio
        net_connect.disable_paging()

        # Captura o hostname limpando os símbolos de prompt
        prompt = net_connect.find_prompt()
        hostname = prompt.replace("#", "").replace(">", "").strip()

        print(f"Conectado com sucesso ao switch: '{hostname}'")
        print("Coletando Tech Support (pode demorar alguns minutos)...")

        # Executa o comando de coleta com timeout de 10 minutos
        tech_support = net_connect.send_command(
            "show tech-support",
            read_timeout=600,
            expect_string=r"#"
        )

        caminho = os.path.join(PASTA_DESTINO, f"{hostname}_{TNOW}_tech-support.txt")

        with open(caminho, "w", encoding="utf-8") as f:
            f.write(tech_support)

        print(f"Arquivo salvo com sucesso em: {caminho}")

    except Exception as err:
        print(f"Erro durante a execução no switch {IP}: {err}")

    finally:
        # Garante o fechamento limpo da conexão
        net_connect.disconnect()
        print(f"Sessão SSH com {IP} finalizada.")
