import string
import random

letras_placa = string.ascii_uppercase
numeros_placa = string.digits

# função que cria a string padrao usanda em placas mercosul
def gerar_string_mercosul():
    placa_mercosul = ""
    #3 primeiras letras da placa
    conjunto_3_letras = random.choices(letras_placa, k=3)
    placa_mercosul += "".join(conjunto_3_letras)
    #Numero unico, 4 digito da placa
    conjunto_numero_unico = random.choice(numeros_placa)
    placa_mercosul += conjunto_numero_unico
    #Letra unica, 5 digito da placa
    conjunto_letra_unica = random.choice(letras_placa)
    placa_mercosul += conjunto_letra_unica
    #2 ultimos numeros da placa
    conjuto_2_numeros = random.choices(numeros_placa, k=2)
    placa_mercosul += "".join(conjuto_2_numeros)
    return placa_mercosul

#função que cria a string padrao usanda em placas do modelo antigo
def gerar_string_padrao_antigo():
    placa_padrao_antigo = ""
    #3 primeiras letras da placa
    conjunto_3_letras = random.choices(letras_placa, k = 3)
    placa_padrao_antigo += "".join(conjunto_3_letras)
    #4 ultimos numeros da placa
    conjunto_4_numeros = random.choices(numeros_placa, k=4)
    #separador entre as letras e numeros
    placa_padrao_antigo += "-"
    placa_padrao_antigo += "".join(conjunto_4_numeros)

    return placa_padrao_antigo




