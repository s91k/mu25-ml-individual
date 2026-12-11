# MU25 Maskininlärning och python - Individuell uppgift
Maskininlärningprojekt som tränar en modell för att förutsäga luftföroreningar (PM2.5, dvs. partikelmassan för partiklar med en diameter upp till 2,5 mikrometer) och ett API som använder modellen.

## Installera och starta API:et
Steg för att installera och köra API:et på Windows:
* Gå till mappen api i terminalen.
* Kör `python -m pip install -r requirements.txt` för att installera dependencies.
* Kör `python app.py` för att start API:et.

## End-points
API:et har endast en end-point (`POST /predict`) som tar emot ett JSON-objekt som innehåller data om nuvarande tid, luftkvalité och vindstyrka och returnerar ett förutsagt PM2.5 en timme fram i tiden.

## Exempelanrop
### Anrop
```
import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "hour": "3",
    "month": "8",
    "PM2.5": "108.0",
    "PM10": "108.0",
    "SO2": "2.0",
    "NO2": "36.0",
    "CO": "800.0",
    "WSPM": "0.6",
    "PM2.5_diff": "-6.0",
    "PM10_diff": "-6.0",
    "SO2_diff": "0.0",
    "NO2_diff": "2.0",
    "CO_diff": "0.0",
    "WSPM_diff": "-1.0"
}

response = requests.post(url, json=data, timeout=10)

print("Status code:", response.status_code)
print("Response:", response.text)
```
### Svar
```
Status code: 200
Response: {
  "future_PM2.5": "108.6"
}
```