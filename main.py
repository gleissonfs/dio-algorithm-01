# Crie uma variável para armazenar o nome e a quantidade de experiência (XP) de um herói, depois utilize uma estrutura de decisão para apresentar alguma das mensagens abaixo:

# Se XP for menor do que 1.000 = Ferro
# Se XP for entre 1.001 e 2.000 = Bronze
# Se XP for entre 2.001 e 5.000 = Prata
# Se XP for entre 5.001 e 7.000 = Ouro
# Se XP for entre 7.001 e 8.000 = Platina
# Se XP for entre 8.001 e 9.000 = Ascendente
# Se XP for entre 9.001 e 10.000= Imortal
# Se XP for maior ou igual a 10.001 = Radiante

# ## Saída

# Ao final deve se exibir uma mensagem:
# "O Herói de nome **{nome}** está no nível de **{nivel}**"


def checkLevel(points):
    if points > 10000:
        level =  "Radiante"
    elif points > 9000 and points <= 10000:
        level =  "Imortal"
    elif points > 8000 and points <= 9000:
        level =  "Ascendente"
    elif points > 7000 and points <= 8000:
        level =  "Platina"
    elif points > 5000 and points <= 7000:
        level =  "Ouro"
    elif points > 2000 and points <= 5000:
        level =  "Prata"
    elif points > 1000 and points <= 20000:
        level =  "Bronze"
    else:
        level = "Ferro"

    return level
    

print("Welcome to Hero academy\n")
name = input("What is your name? ")
score = input("How many points do you have? ")
print(f"\n\nWait a moment {name}, we are seeing which level are you....\n")

level = checkLevel(int(score))

print(f"The hero called {name} is in the level of: {level}")
