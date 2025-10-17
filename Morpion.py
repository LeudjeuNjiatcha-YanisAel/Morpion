import tkinter


global player
def switch_player():
    global player
    if player == 'X':
        player = 'O'
    else :
        player = 'X'

def check(ligne,column):
    
    # Victoire Horizontalement
    count = 0
    for i in range(3):
        current = buttons[i][column]
        if current['text'] == switch_player:
             count +=1
    if count == 3:
        print("Vous avez gagner horizontalement")
    
    # Victoire Verticalement
    count = 0
    for i in range(3):
        current = buttons[ligne][i]
        if current['text'] == switch_player:
             count +=1
    if count == 3:
        print("Vous avez gagner verticalement")
    
    # Victoire Oblique
    count = 0
    for i in range(3):
        current = buttons[i][i]
        if current['text'] == switch_player:
             count +=1
    if count == 3:
        print("Vous avez gagner Obliquement")
    
    # Victoire Oblique sens inverse
    count = 0
    for i in range(3):
        current = buttons[i][2-i]
        if current['text'] == switch_player:
             count +=1
    if count == 3:
        print("Vous avez gagner Obliquement Inverse")
    
# Definition des fonction
def symbols(row,column):
    print("click",row,column)
    
    # Ici on recupere la position du click pour placer notre X ou O
    click_button = buttons[row][column]
    click_button.config(text=player)
    check(row,column)
    switch_player()

# Grille Du Jeu
def grille():
    for i in range(3):
        tempo = []
        for j in range(3):
            button = tkinter.Button(window,command=lambda l=i,c=j : symbols(l,c),font=("Arial",20),bg="#fff",width=8,height=5)
            # Grid permet de dire la ou on veut placer notre bouton
            button.grid(row=i,column=j)
            tempo.append(button)
        buttons.append(tempo)
    
# Creation de la fenetre
window = tkinter.Tk()
window.title("Jeu Du Morpion")
window.minsize(500,500)

# Stockage
buttons = []
#Definitions de notre premier joueur
player = 'X'
# Appele de notre fonction pour generer la grille
grille()
# Lancement de ma fenetre principale
window.mainloop()


