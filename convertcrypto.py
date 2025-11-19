from flask import Flask, render_template_string, request #
import requests

app = Flask(__name__) #

HTML = '''
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <title>Конвертер криптовалют</title>
</head>
<body style="background: #000; font-family: 'Comic Sans MS'; font-weight: bold; font-size: 20px;">

  <div style="background: #fff; color: #000; width: 400px; margin: 50px auto; padding: 30px; border-radius: 10px; text-align: center;">
    <h2>Конвертер криптовалют</h2>
    <form method="post">
      <div style="margin-bottom: 10px;">
        <input type="number" name="amount" value="1" min="0" step="any" placeholder="Сумма" style="width: 100%;">
      </div>
      <div style="margin-bottom: 10px;">
        <select name="crypto" style="width: 100%;">
          <option value="BTC">BTC</option>
          <option value="ETH">ETH</option>
          <option value="XRP">XRP</option>
          <option value="SOL">SOL</option>
          <option value="TON">TON</option>
        </select>
      </div>
      <div style="margin-bottom: 10px;">
        <select name="currency" style="width: 100%;">
          <option value="USDT">USDT</option>
          <option value="BTC">BTC</option>
          <option value="EUR">EUR</option>
        </select>
      </div>
      <div style="margin-bottom: 10px;">
        <input type="submit" value="Конвертировать" style="width: 100%;"> #
      </div>
    </form>

    {% if result %}
      <p style="background: #C0C0C0; color: #000; padding: 10px; border-radius: 5px;">
        <strong>Результат:</strong> {{ result }}
      </p>
    {% endif %}
  </div>

</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            crypto = request.form['crypto']
            currency = request.form['currency']
            if amount <= 0:
                raise ValueError("Введите корректную сумму") 

            total = calculate_total(amount, crypto, currency)
            result = f"{amount} {crypto} = {total:.2f} {currency}"
        except Exception as e:
            result = f"Ошибка: {e}"

    return render_template_string(HTML, result=result)

def calculate_total(amount, crypto, currency):
    exchange = calculate_coins(f"{crypto}{currency}")
    return exchange * amount

def calculate_coins(pair):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={pair}"
    response = requests.get(url)
    if not response.ok:
        raise Exception(f"Пара {pair} не найдена")
    return float(response.json()['price'])

if __name__ == '__main__':
    print("→ http://127.0.0.1:5000 ←")
    app.run()


