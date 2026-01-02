import smtplib
import ssl
from email.message import EmailMessage


def send_email(message, receiver):
    host = "smtp.gmail.com"
    port = 465

    username = "harshithac2012@gmail.com"
    password = "ahre oevf yzbh mhwj"

    msg = EmailMessage()
    msg["From"] = username
    msg["To"] = receiver
    msg["Subject"] = "Tesla News Updates"
    msg.set_content(message)
    
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.send_message(msg)