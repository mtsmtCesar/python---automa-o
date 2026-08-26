import time 
import requests
from plyer import notification #Exibe notificação automaticamente na tela inferior a direita do windows


#Configurações do monitoramento
MOEDAS = "USD-BRL,EUR-BRL"
API_URL = f"https://economia.awesomeapi.com.br/json/last/{MOEDAS}"
INTERVALO_SEGUNDOS = 1800 

def obter_cotacoes():
    # Consultar a API financeira e retorna os dados atualizados.
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Erro ao obter cotações: {e}")
        return None
    
def enviar_notificacao(titulo, mensagem):
    # Envia uma notificação ao usuário.
    try:
        notification.notify(
            title = titulo,
            message = mensagem,
            timeout = 10 #Tempo de exibição da notificação em segundos 
        )
    except Exception as e:
        print(f"Erro ao enviar notificação: {e}")

def monitorar_mercado():
    # Função principal que monitora o mercado e envia notificações.
    print("Monitor de câmbio iniciado com sucesso!")
    print(f"Visualizando cotações a cada {INTERVALO_SEGUNDOS // 60} minutos.")

    while True:
        dados = obter_cotacoes()

        if dados:
            # Extrai os dados do Dólar
            usd_bid = float(dados["USDBRL"]["bid"])
            usd_pct = dados["USDBRL"]["pctChange"]

            # Extrai os dados do Euro
            eur_bid = float(dados["EURBRL"]['bid'])
            eur_pct = dados["EURBRL"]["pctChange"]

            # Montar o conteúdo das mensagens
            titulo = "Cotações em tempo real"
            mensagem = (
                f"Dólar: R$ {usd_bid:.2f} ({usd_pct}%)\n"
                f"Euro: R$ {eur_bid:.2f} ({eur_pct}%)"
            )

            # Dispara os alertas
            enviar_notificacao(titulo, mensagem)
            print(f"[{time.strftime('%H:%M:%S')}] Notificação enviada:\n{mensagem}\n")


        # Aguarda o tempo definindo antes da próxima consulta
        time.sleep(INTERVALO_SEGUNDOS)

if __name__ == "__main__":
    monitorar_mercado()
