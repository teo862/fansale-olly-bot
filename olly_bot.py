import time
import requests
from bs4 import BeautifulSoup
from datetime import datetime

# 🔹 Inserisci direttamente il tuo token e chat ID qui
TOKEN = "8015941882:AAHMl-rlsZhbaJmpNqLCSmsAmqXZt56otjE"
CHAT_ID = "28882567"

URL = "https://www.fansale.it/tickets/all/olly/785187"
HEADERS = {"User-Agent": "Mozilla/5.0"}

seen_links = set()

def send_telegram(msg):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": msg}
    )

def check_fansale():
    r = requests.get(URL, headers=HEADERS, timeout=15)
    soup = BeautifulSoup(r.text, "html.parser")
    for a in soup.find_all("a", href=True):
        link = a["href"]
        text = a.get_text(separator=" ", strip=True).lower()
        if "assago" in text or "torino" in text:
            if "/fansale/" in link:
                full_link = "https://www.fansale.it" + link
                if full_link not in seen_links:
                    seen_links.add(full_link)
                    message = (
                        "🎫 NUOVO BIGLIETTO OLLY!\n\n"
                        f"🔗 {full_link}\n\n"
                        f"⏰ {datetime.now().strftime('%H:%M:%S')}"
                    )
                    send_telegram(message)

def main():
    send_telegram("🤖 Bot FanSALE Olly attivo!\nControllo ogni 60 secondi.")
    while True:
        try:
            check_fansale()
            time.sleep(60)
        except Exception as e:
            send_telegram(f"⚠️ Errore bot: {e}")
            time.sleep(120)

if name == "__main__":
    main()
