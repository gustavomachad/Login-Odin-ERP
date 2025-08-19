import odin_login
import odin_logout

if __name__ == '__main__':
    # Chama a função login_odin do módulo odin_login
    bot = odin_login.login_odin(" ", " ")

    # Aqui você pode realizar as ações no sistema Odin. 
  

    # Chama a função logout_odin do módulo odin_logout
    odin_logout.logout_odin(bot)
