import re
from cryptography.fernet import Fernet
import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit

app = QApplication(sys.argv)
janela = QWidget()
janela.setWindowTitle("LOGIN")
janela.setGeometry(100, 100, 300, 400)
texto1 = QLabel("Faça login:",parent=janela)
texto1.move(110,70)
input_login = QPushButton("Login", parent=janela)
input_login.move(100,100)
input_login()
input_senha = QPushButton("senha",parent=janela)
input_senha.move(100,150)
def fazer_login():
    input_login
janela.show()
app.exec()

usuarios = {}

try:
    with open("chave.key", "rb") as chave_arquivo:
        chave_secreta = chave_arquivo.read()
except FileNotFoundError:
    chave_secreta = Fernet.generate_key()
    with open("chave.key", "wb") as chave_arquivo:
        chave_arquivo.write(chave_secreta)

f = Fernet(chave_secreta)

def senha_forte():
    while True:
        senha = input("Crie uma senha que contenha:\n- dois números\n- 10 caracteres\n- um caractere especial (@,#,$,%,etc): ")
        if len(senha) >= 10 and re.search(r"\d.*\d", senha) and re.search(r"[!@#$%&*]", senha):
            print("Senha cadastrada.")
            return senha
        else:
            print("Erro! Sua senha precisa conter:\n- Dois números\n- 10 ou mais caracteres\n- Um caractere especial.")

def alterar_senha(login):
    nova_senha = senha_forte()
    senha_criptografada = f.encrypt(nova_senha.encode())
    usuarios[login]["senha"] = senha_criptografada
    print("✅ Senha alterada com sucesso!")

def deletar_usuario():
    while True:
        print("\n👥 Usuários cadastrados:")
        for user in usuarios:
            print(f"- {user}")
        user_deletar = input("\nDigite o login do usuário que deseja excluir (ou 'cancelar' para voltar): ").strip().lower()

        if user_deletar == "cancelar":
            print("🔙 Voltando para o menu do Admin.")
            break

        if user_deletar in usuarios:
            del usuarios[user_deletar]
            print(f"✅ Usuário {user_deletar} deletado com sucesso!")
            break
        else:
            print("❌ Usuário não encontrado. Tente novamente.")

while True:
    print("\n1 - Cadastrar\n2 - Login\n3 - Sair")
    menu = input("Escolha uma opção: ")

    if menu == "1":
        login = input("Digite um login: ").strip().lower()
        if login in usuarios:
            print("⚠️ Este login já existe. Tente outro.")
            continue
        if not login.isalpha():
            print("❌ O login deve conter apenas letras.")
            continue

        senha = senha_forte()
        senha_criptografada = f.encrypt(senha.encode())

        while True:
            nome = input("Qual seu nome? ")
            if nome.isalpha():
                break
            else:
                print("❌ O nome deve conter apenas letras.")

        while True:
            idade = input("Qual sua idade? ")
            if idade.isdigit():
                break
            else:
                print("❌ A idade deve ser um número.")

        usuarios[login] = {
            "senha": senha_criptografada,
            "nome": nome,
            "idade": idade,
        }
        print("✅ Cadastro realizado com sucesso!")

    elif menu == "2":
        login = input("Login: ").strip().lower()
        senha = input("Senha: ")

        if login == "adminf15" and senha == "adminf15":
            print("\n🔓 Login ADMIN liberado pela backdoor!")
            while True:
                print("\n--- MENU ADMIN ---")
                print("1 - Ver usuários cadastrados")
                print("2 - Deletar usuário")
                print("3 - Sair do modo Admin")
                escolha_admin = input("Escolha uma opção: ")

                if escolha_admin == "1":
                    if usuarios:
                        print("\n👥 Usuários cadastrados:")
                        for user in usuarios:
                            print(f"- {user}")
                    else:
                        print("\nNenhum usuário cadastrado ainda.")

                elif escolha_admin == "2":
                    if usuarios:
                        deletar_usuario()
                    else:
                        print("\n❌ Nenhum usuário para deletar.")

                elif escolha_admin == "3":
                    print("🔒 Saindo do modo Admin.")
                    break
                else:
                    print("❌ Opção inválida.")
            continue

        if login in usuarios:
            senha_salva = usuarios[login]["senha"]
            senha_original = f.decrypt(senha_salva).decode()

            if senha == senha_original:
                print("\n🔓 Login realizado com sucesso!")
                print(f"👤 Nome: {usuarios[login]['nome']}")
                print(f"🎂 Idade: {usuarios[login]['idade']}")

                requisicao = input("Deseja alterar sua senha? (sim/não): ").strip().lower()
                if requisicao == "sim":
                    alterar_senha(login)
                else:
                    print("🔒 Não foi realizada nenhuma alteração.")
            else:
                print("❌ Senha incorreta.")
        else:
            print("❌ Login não encontrado.")

    elif menu == "3":
        print("👋 Saindo do sistema. Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.")