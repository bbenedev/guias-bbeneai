import smtplib
from email.message import EmailMessage

tienda = 'tienda@example.com'
clientes = 'ana@example.com, luis@example.com, sofia@example.com'

m = EmailMessage()
m['From'] = tienda
m['To'] = tienda
m['Bcc'] = clientes
m['Subject'] = 'Promo'
m.set_content('Hoy 20 % de descuento')

with smtplib.SMTP('127.0.0.1', 2525) as s:
    s.send_message(m)
print('Enviado')
