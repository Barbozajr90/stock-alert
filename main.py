import os
import time
import yfinance as yf
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
INTERVALO = 60

ALERTAS = {
    "PETR4.SA": ('abaixo', 42.51),
    "VALE3.SA": ('acima', 58.16),
    "BBDC3.SA": ('acima', 13.63),
    "MXRF11.SA": ('acima', 8.61)
}

def preco_atual(ticker):
    return yf.Ticker(ticker).fast_info['last_price']

def enviar(mensagem):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": mensagem},
        timeout=10
    )

def atingiu(condicao, alvo, preco):
    return preco >= alvo if condicao == "acima" else preco <= alvo

def main():

    if not TOKEN or not CHAT_ID:
        raise ValueError("As credenciais do Telegram não foram encontradas")

    disparados = set()

    while True:
        for ticker , (condicao, alvo) in ALERTAS.items():
            try:
                preco = preco_atual(ticker)
            except Exception as erro:
                print(f"{ticker}: erro ao buscar preço ({erro})")
                continue

            print(f"{ticker}: R$ {preco:.2f}")
    
            if atingiu(condicao, alvo, preco):
                if ticker not in disparados:
                    enviar(f"{ticker} está {condicao} de R$ {alvo:.2f}. Preço atual: R$ {preco:.2f}")
                    disparados.add(ticker)
            else:
                disparados.discard(ticker)

        time.sleep(INTERVALO)

if __name__ == "__main__":
    main()