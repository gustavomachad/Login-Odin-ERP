from botcity.core import DesktopBot
import time
import os

def not_found(label):
    print(f"Elemento '{label}' não encontrado.")
    exit(1)

def logout_odin(bot: DesktopBot):
  
    time.sleep(1)

 
    if not bot.find("Logoff", matching=0.97, waiting_time=10000):
        not_found("Logoff")
    bot.click()
    time.sleep(1)

 
    if not bot.find("Confirmar", matching=0.97, waiting_time=10000):
        not_found("Confirmar")
    bot.click()


    os.system("taskkill /f /im Odin.exe")
