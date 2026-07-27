import pywhatkit as kit
import pandas as pd
import openpyxl

# Lê a primeira aba do arquivo Excel
dados = pd.read_excel('encomenda.xlsx')
valores_validos = {"SIM", "NÃO"}

for i in range(len(dados)):
    if dados.loc[i, "encomenda"] == "SIM":
        telefone = str(dados.loc[i, "telefone"])
        nome = str(dados.loc[i, "nome"])
        kit.sendwhatmsg_instantly("+" + telefone, f"MENSAGEM AUTOMATICA: Olá, {nome}! Você tem uma encomenda na portaria para retirar.")

print("Mensagens enviadas com sucesso!")

    