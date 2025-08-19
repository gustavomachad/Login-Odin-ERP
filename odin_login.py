from botcity.core import DesktopBot
import subprocess

def not_found(label):
    print(f"Elemento '{label}' não encontrado.")
    exit(1)

def login_odin(usuario, senha, alias="odin"):
    bot = DesktopBot()

    subprocess.Popen(
        [r" ", # Colocar o caminho completo do executavel
         f"username={usuario}",
         f"password={senha}",
         f"alias={alias}"],
        cwd=r" " # Colocar a pasta do executavel
    )

    bot.wait(10000)  
     
    if not bot.find("usuario", matching=0.97, waiting_time=10000):
        not_found("usuario")
    bot.click()
    for _ in range(20):
        bot.backspace()
    bot.type_keys(usuario)
    bot.tab()

    bot.type_keys(senha)

    if not bot.find("ok", matching=0.97, waiting_time=10000):
        not_found("ok")
    bot.click()

    return bot 