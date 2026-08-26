import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import credenciais as cred


#Lista com os links dos seus aplicativos:
links_app = [ "https://teams.cloud.microsoft/",
            "https://netbox-homol.al.sp.gov.br",
            "https://netbox-homol.al.sp.gov.br/plugins/netbox_topology_views/topology/?show_cables=True&show_logical_connections=True&show_single_cable_logical_conns=True&show_circuit=True&site_id=1&role_id=3&role_id=14&role_id=4&role_id=5&role_id=6&role_id=7&role_id=8&role_id=11&role_id=9&role_id=15&role_id=10",
            "https://netbox.al.sp.gov.br/",
            "https://172.20.0.180:3000/playlists/play/aecqng9bhhhj4a?kiosk=true&autofitpanels=true",
            "https://172.26.0.100/ap_list",
            "https://172.26.0.103:4343/",
            "https://172.26.0.101/insight/auth_login",
            "https://172.26.0.101/guest/mac_list.php",
            "https://172.26.0.101/tips/tipsLogin.action#tipsDashboard.action",
            "http://172.21.13.32:9000/dashboards/68c98c5e315f2ea0e0ccb87a",
            "http://172.20.0.105:8000/",
            "https://172.26.0.101/guest/mac_list.php",
            "https://172.26.0.101/tips/tipsContent.action#tipsDashboard.action",
            "https://zabbix.al.sp.gov.br/index.php",
            "https://macvendors.com/"
]

# Comandos fundamentais para ignorar CAs e Certificados corporativos não confiáveis
chrome_options = Options()
chrome_options.add_argument('--ignore-certificate-errors')
chrome_options.add_argument('--ignore-ssl-errors=yes')
chrome_options.add_argument('--allow-insecure-localhost')
chrome_options.add_argument('--disable-web-security') # Desativa barreiras de segurança web para intranets
chrome_options.add_argument('--no-sandbox')

chrome_options.add_argument('--disable-dev-shm-usage')

# Ignora políticas de revogação de certificados que travam a Intranet
chrome_options.add_argument('--disable-ssl-allow-untrusted-certificate-authority')

#FORÇA O SELENIUM A ACEITAR CERTIFICADOS COM ERRO DE NOME /IP (Solução do problema)
chrome_options.set_capability("acceptInsecureCerts", True)

#Inicializa o Chrome baixando o driver correto automaticamente
servico = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=servico, options=chrome_options)

def realizar_login(url):
    wait = WebDriverWait(driver, 10)

    # ---Fluxo Microsoft (Teams) ---
    if "teams.cloud.microsoft"  in url:
        try:
            # 1. Campo de E-mail (Identificador oficial: name="loginfmt")
            campo_user = wait.until(EC.presence_of_element_located((By.NAME, "loginfmt")))
            campo_user.send_keys(cred.EMAIL_USER)

            # Botão Avançar/Avançar (Identificador oficial: id="idSIButton9")
            botao_proximo = driver.find_element(By.ID, "idSIButton9")
            botao_proximo.click()

            # 2. Campo de Senha (Aguardando animação de transição de tela - id="i0118")
            campo_senha = wait.until(EC.presence_of_element_located((By.ID, "i0118")))
            campo_senha.send_keys(cred.EMAIL_SENHA)

            # Botão Entrar (Identificador oficial: id="idSIButton9")
            botao_entrar = wait.until(EC.element_to_be_clickable((By.ID, "idSIButton9")))
            botao_entrar.click()

            print("Login enviado no Microsoft Teams.")

        except Exception as e:
            print(f"Erro ao logar no Microsoft Teams: {e}")

    # --- FLUXO NetBox (Produção e Homologação) ---
    elif "netbox.al.sp.gov.br" in url:
        try:
            # Caso a página demore ou precise de clicar em 'Sign In'
            if login not in driver.current_url and not url.endswith("/login/"):
                # Força ir para tela de ligin se não estiver nela
                driver.get()

            campo_user = wait.until(EC.presence_of_element_located((By.NAME, "username")))
            campo_user.send_keys(cred.NETBOX_USER)
            campo_pass = driver.find_element(By.NAME, "password")
            campo_pass.send_keys(cred.NETBOX_SENHA)
            campo_pass.submit()
            print("Login enviado no Netbox.")



print("Iniciando a abertura dos sistemas com bypass de certificado corporativo...")

# Abre o primeiro link da lista na primeira aba
driver.get(links_app[0])
time.sleep(2)

# Abre os outros links em novas abas:
for link in links_app[1:]:
    try:
        driver.execute_script(f"window.open('{link}', '_blank');")
        time.sleep(1.2)
    except Exception as e:
        print(f"Não foi possível abrir o link:{link}. Erro: {e}")

# O navegador continuará aberto até você dar Enter no terminal
input("Pressione Enter no terminal para fechar o navegador...")
driver.quit() 