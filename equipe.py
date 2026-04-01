import connection

perso_test = [
    {
        "name": "Mario",
    },
    {
        "name": "Luigi",
    }
]

def get_personnage():
    # return list(connection.db["characters"].find())
    return perso_test

def afficher_personnage():
    personnages = get_personnage()
    index = 0
    for character in personnages:
        print(f"{index} - Nom : {character['name']}")
        index += 1

def team_complete(_equipe):
    if len (_equipe) >= 3:
        return True

def choisir_equipe():
    player_team =  []
    personnages = get_personnage()
    afficher_personnage()
    while not team_complete(player_team):
        print(f"Voici votre équipe pour l'heure : {player_team}")
        choix= int(input("Entrez le personnage"))
        if 0 <= choix <= len (personnages) -1:
            if personnages[choix] in player_team:
                print("Ce personnage est deja pris")
            else:
                player_team.append(personnages[choix])
        else:
            print("Erreur")
    return player_team
#Faire en sorte que le joueur puisse choisir son premier personage
        
        
#Retirer le personnage choisit de la liste

#Faire en sorte que le joueur puisse choisir son second personnage

#Retirer le personnage choisit de la liste

#Faire en sorte que le joueur puisse choisir son troisiéme personnage

#Afficher un message avec l'équipe complete

choisir_equipe()