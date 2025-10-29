import requests
from django.shortcuts import render

def currency_converter(request):
    # Fetch latest exchange rates (base: EUR)
    url = "https://api.frankfurter.app/latest"
    response = requests.get(url)
    data = response.json()
    
    currencies = list(data['rates'].keys())
    currencies.append('EUR')  # include base currency

    converted = None
    from_currency = to_currency = amount = ''

    if request.method == 'POST':
        from_currency = request.POST['from_currency']
        to_currency = request.POST['to_currency']
        amount = request.POST['amount']

        if from_currency and to_currency and amount:
            if from_currency == to_currency:
                converted = amount
            else:
                query = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}"
                res = requests.get(query)
                converted = res.json()['rates'][to_currency]

    return render(request, 'converter/converter.html', {
        'currencies': sorted(currencies),
        'converted': converted,
        'from_currency': from_currency,
        'to_currency': to_currency,
        'amount': amount
    })
