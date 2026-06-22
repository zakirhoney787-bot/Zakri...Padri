import requests as req

def currency_con(frm , to,amt):
    data=req.get(f'https://open.er-api.com/v6/latest/{frm}')
    currencies=data.json()
    print(f'From curreny : {frm}')
    print(f"To currency : {to}")
    print(f"Result : {currencies['rates'][to]*amt}")

fromm=input("From currency : ").upper()
to=input("To currency : ").upper()
amount=int(input("Enter the amount here : \n"))
currency_con(fromm,to,amount)