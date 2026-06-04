from turtle import*
import turtle
liste=[]
liste2=[]
x=False
joueur1=[0]
rook_blanc_gauche=[]
rook_blanc_droit=[]
rook_noir_gauche=[]
rook_noir_droit=[]
stop=[]
promotion_ok=[]
mouvement_ok=[]
piece_promu_blanc=[]
piece_promu_noir=[]
cordonnee=[]
echec_des_noir=[]
hideturtle()



#===============================================================================
# IMPLEMENTATION DES PIECE DANS PYTHON DEPUIS UNICODE
#===============================================================================

def pion(x,y,taille):
     goto(x,y)
     write('\u265F', font=('Arial Unicode MS', taille))

def cavalier(x,y,taille):
     goto(x,y)
     write('\u265E', font=('Arial Unicode MS', taille))

def fou(x,y,taille):
     goto(x,y)
     write('\u265D', font=('Arial Unicode MS', taille))

def tour(x,y,taille):
     goto(x,y)
     write('\u265C', font=('Arial Unicode MS', taille))

def roi(x,y,taille):
      goto(x,y)
      write('\u265A', font=('Arial Unicode MS', taille))

def dame(x,y,taille):
     goto(x,y)
     write('\u265B', font=('Arial Unicode MS', taille))

#===============================================================================
# INTERACTIVITE DES DIFFERENTES CASES
#===============================================================================

def cliquer_gauche(x,y):
    """Revoie la case dans laquelle se trouve le curseur"""
    # Ligne 8 (haut) ===========================================================
    if -300<x<-225 and 225<y<301 :
        print('Case a8')
        if stop==[]:
            mouvement(-300,300,0,0,2)

    if -226<x<-150 and 225<y<301:
        print("Case b8")
        if stop==[]:
            mouvement(-225,300,0,1,1)

    if -151<x<-75 and 225<y<301:
        print("Case c8")
        if stop==[]:
            mouvement(-150,300,0,2,2)

    if -76<x<0 and 225<y<301:
        print("Case d8")
        if stop==[]:
            mouvement(-75,300,0,3,1)

    if -1<x<75 and 225<y<301:
        print("Case e8")
        if stop==[]:
            mouvement(0,300,0,4,2)

    if 74<x<150 and 225<y<301:
        print("Case f8")
        if stop==[]:
            mouvement(75,300,0,5,1)

    if 149<x<225 and 225<y<301:
        print("Case g8")
        if stop==[]:
            mouvement(150,300,0,6,2)

    if 224<x<300 and 225<y<301:
        print("Case h8")
        if stop==[]:
            mouvement(225,300,0,7,1)

    # Ligne 7 ==================================================================
    if -300<x<-225 and 150<y<226:
        print('Case a7')
        if stop==[]:
            mouvement(-300,225,1,0,1)

    if -226<x<-150 and 150<y<226:
        print("Case b7")
        if stop==[]:
            mouvement(-225,225,1,1,2)

    if -151<x<-75 and 150<y<226:
        print("Case c7")
        if stop==[]:
            mouvement(-150,225,1,2,1)

    if -76<x<0 and 150<y<226:
        print("Case d7")
        if stop==[]:
            mouvement(-75,225,1,3,2)

    if -1<x<75 and 150<y<226:
        print("Case e7")
        if stop==[]:
            mouvement(0,225,1,4,1)

    if 74<x<150 and 150<y<226:
        print("Case f7")
        if stop==[]:
            mouvement(75,225,1,5,2)

    if 149<x<225 and 150<y<226:
        print("Case g7")
        if stop==[]:
            mouvement(150,225,1,6,1)

    if 224<x<300 and 150<y<226:
        print("Case h7")
        if stop==[]:
            mouvement(225,225,1,7,2)

    # Ligne 6 ==================================================================
    if -300<x<-225 and 75<y<151:
        print('Case a6')
        if stop==[]:
            mouvement(-300,150,2,0,2)

    if -226<x<-150 and 75<y<151:
        print('Case b6')
        if stop==[]:
            mouvement(-225,150,2,1,1)

    if -151<x<-75 and 75<y<151:
        print("Case c6")
        if stop==[]:
            mouvement(-150,150,2,2,2)

    if -76<x<0 and 75<y<151:
        print("Case d6")
        if stop==[]:
            mouvement(-75,150,2,3,1)

    if -1<x<75 and 75<y<151:
        print("Case e6")
        if stop==[]:
            mouvement(0,150,2,4,2)

    if 74<x<150 and 75<y<151:
        print("Case f6")
        if stop==[]:
            mouvement(75,150,2,5,1)

    if 149<x<225 and 75<y<151:
        print("Case g6")
        if stop==[]:
            mouvement(150,150,2,6,2)

    if 224<x<300 and 75<y<151:
        print("Case h6")
        if stop==[]:
            mouvement(225,150,2,7,1)

    # Ligne 5 ==================================================================
    if -300<x<-225 and 0<y<76:
        print('Case a5')
        if stop==[]:
            mouvement(-300,75,3,0,1)

    if -226<x<-150 and 0<y<76:
        print("Case b5")
        if stop==[]:
            mouvement(-225,75,3,1,2)

    if -151<x<-75 and 0<y<76:
        print("Case c5")
        if stop==[]:
            mouvement(-150,75,3,2,1)

    if -76<x<0 and 0<y<76:
        print("Case d5")
        if stop==[]:
            mouvement(-75,75,3,3,2)

    if -1<x<75 and 0<y<76:
        print("Case e5")
        if stop==[]:
            mouvement(0,75,3,4,1)

    if 74<x<150 and 0<y<76:
        print("Case f5")
        if stop==[]:
            mouvement(75,75,3,5,2)

    if 149<x<225 and 0<y<76:
        print("Case g5")
        if stop==[]:
            mouvement(150,75,3,6,1)

    if 224<x<300 and 0<y<76:
        print("Case h5")
        if stop==[]:
            mouvement(225,75,3,7,2)

    # Ligne 4 ==================================================================
    if -300<x<-225 and -75<y<1:
        print('Case a4')
        if stop==[]:
            mouvement(-300,0,4,0,2)

    if -226<x<-150 and -75<y<1:
        print("Case b4")
        if stop==[]:
            mouvement(-225,0,4,1,1)

    if -151<x<-75 and -75<y<1:
        print("Case c4")
        if stop==[]:
            mouvement(-150,0,4,2,2)

    if -76<x<0 and -75<y<1:
        print("Case d4")
        if stop==[]:
            mouvement(-75,0,4,3,1)

    if -1<x<75 and -75<y<1:
        print("Case e4")
        if stop==[]:
            mouvement(0,0,4,4,2)

    if 74<x<150 and -75<y<1:
        print("Case f4")
        if stop==[]:
            mouvement(75,0,4,5,1)

    if 149<x<225 and -75<y<1:
        print("Case g4")
        if stop==[]:
            mouvement(150,0,4,6,2)

    if 224<x<300 and -75<y<1:
        print("Case h4")
        if stop==[]:
            mouvement(225,0,4,7,1)

    # Ligne 3 ==================================================================
    if -300<x<-225 and -150<y<-74:
        print('Case a3')
        if stop==[]:
            mouvement(-300,-75,5,0,1)

    if -226<x<-150 and -150<y<-74:
        print("Case b3")
        if stop==[]:
            mouvement(-225,-75,5,1,2)

    if -151<x<-75 and -150<y<-74:
        print("Case c3")
        if stop==[]:
            mouvement(-150,-75,5,2,1)

    if -76<x<0 and -150<y<-74:
        print("Case d3")
        if stop==[]:
            mouvement(-75,-75,5,3,2)

    if -1<x<75 and -150<y<-74:
        print("Case e3")
        if stop==[]:
            mouvement(0,-75,5,4,1)

    if 74<x<150 and -150<y<-74:
        print("Case f3")
        if stop==[]:
            mouvement(75,-75,5,5,2)

    if 149<x<225 and -150<y<-74:
        print("Case g3")
        if stop==[]:
            mouvement(150,-75,5,6,1)

    if 224<x<300 and -150<y<-74:
        print("Case h3")
        if stop==[]:
            mouvement(225,-75,5,7,2)

    # Ligne 2 ==================================================================
    if -300<x<-225 and -225<y<-149:
        print('Case a2')
        if stop==[]:
            mouvement(-300,-150,6,0,2)

    if -226<x<-150 and -225<y<-149:
        print("Case b2")
        if stop==[]:
            mouvement(-225,-150,6,1,1)

    if -151<x<-75 and -225<y<-149:
        print("Case c2")
        if stop==[]:
            mouvement(-150,-150,6,2,2)

    if -76<x<0 and -225<y<-149:
        print("Case d2")
        if stop==[]:
            mouvement(-75,-150,6,3,1)

    if -1<x<75 and -225<y<-149:
        print("Case e2")
        if stop==[]:
            mouvement(0,-150,6,4,2)

    if 74<x<150 and -225<y<-149:
        print("Case f2")
        if stop==[]:
            mouvement(75,-150,6,5,1)

    if 149<x<225 and -225<y<-149:
        print("Case g2")
        if stop==[]:
            mouvement(150,-150,6,6,2)

    if 224<x<300 and -225<y<-149:
        print("Case h2")
        if stop==[]:
            mouvement(225,-150,6,7,1)

    # Ligne 1 ==================================================================
    if -300<x<-225 and -300<y<-224:
        print('Case a1')
        if stop==[]:
            mouvement(-300,-225,7,0,1)

    if -226<x<-150 and -300<y<-224:
        print("Case b1")
        if stop==[]:
            mouvement(-225,-225,7,1,2)

    if -151<x<-75 and -300<y<-224:
        print("Case c1")
        if stop==[]:
            mouvement(-150,-225,7,2,1)

    if -76<x<0 and -300<y<-224:
        print("Case d1")
        if stop==[]:
            mouvement(-75,-225,7,3,2)

    if -1<x<75 and -300<y<-224:
        print("Case e1")
        if stop==[]:
            mouvement(0,-225,7,4,1)

    if 74<x<150 and -300<y<-224:
        print("Case f1")
        if stop==[]:
            mouvement(75,-225,7,5,2)

    if 149<x<225 and -300<y<-224:
        print("Case g1")
        if stop==[]:
            mouvement(150,-225,7,6,1)

    if 224<x<300 and -300<y<-224:
        print("Case h1")
        if stop==[]:
            mouvement(225,-225,7,7,2)

    # PROMOTION ========================================
    if -480<x<-405 and 0<y<75:
        #tour
        if promotion_ok==[1]:
            if piece_promu_blanc==[1]:
                plateau[liste2[2]][liste2[3]]=106
                piece_promu_blanc.pop()
                x=106
            if piece_promu_noir==[1]:
                plateau[liste2[2]][liste2[3]]=105
                piece_promu_noir.pop()
                x=105
            if plateau[liste2[2]][liste2[3]]!=0:
                remplire_case(liste2[0],liste2[1],liste2[4])
            remplire_case(liste[1],liste[2],liste[5])
            redessiner_piece(x,liste2[0],liste2[1]-75,1)
            plateau[liste[3]][liste[4]]=0
            for i in range(8):
                print(plateau[i])
            for i in range(6):
                liste.pop()
            for i in range(5):
                liste2.pop()
            promotion_ok.pop()
            penup()
            goto(-490,85)
            pendown()
            color(128,128,128)
            begin_fill()
            for i in range (4):
                forward(175)
                left(90)
            end_fill()
            remplire_en_gris()

    if -480<x<-405 and -75<y<-1:
        #dame
        if promotion_ok==[1]:
            if piece_promu_blanc==[1]:
                plateau[liste2[2]][liste2[3]]=8
                x=8
            if piece_promu_noir==[1]:
                plateau[liste2[2]][liste2[3]]=7
                x=7
            if plateau[liste2[2]][liste2[3]]!=0:
                remplire_case(liste2[0],liste2[1],liste2[4])
            remplire_case(liste[1],liste[2],liste[5])
            redessiner_piece(x,liste2[0],liste2[1]-75,1)
            plateau[liste[3]][liste[4]]=0
            for i in range(8):
                print(plateau[i])
            for i in range(6):
                liste.pop()
            for i in range(5):
                liste2.pop()
            promotion_ok.pop()
            penup()
            goto(-490,85)
            pendown()
            color(128,128,128)
            begin_fill()
            for i in range (4):
                forward(175)
                left(90)
            end_fill()
            remplire_en_gris()

    if -406<x<-331 and 0<y<75:
        #fou
        if promotion_ok==[1]:
            if piece_promu_blanc==[1]:
                plateau[liste2[2]][liste2[3]]=6
                x=6
            if piece_promu_noir==[1]:
                plateau[liste2[2]][liste2[3]]=5
                x=5
            if plateau[liste2[2]][liste2[3]]!=0:
                remplire_case(liste2[0],liste2[1],liste2[4])
            remplire_case(liste[1],liste[2],liste[5])
            redessiner_piece(x,liste2[0],liste2[1]-75,1)
            plateau[liste[3]][liste[4]]=0
            for i in range(8):
                print(plateau[i])
            for i in range(6):
                liste.pop()
            for i in range(5):
                liste2.pop()
            promotion_ok.pop()
            penup()
            goto(-490,85)
            pendown()
            color(128,128,128)
            begin_fill()
            for i in range (4):
                forward(175)
                left(90)
            end_fill()
            remplire_en_gris()

    if -406<x<-331 and -75<y<-1:
        #cav
        if promotion_ok==[1]:
            if piece_promu_blanc==[1]:
                plateau[liste2[2]][liste2[3]]=4
                x=4
            if piece_promu_noir==[1]:
                plateau[liste2[2]][liste2[3]]=3
                x=3
            if plateau[liste2[2]][liste2[3]]!=0:
                remplire_case(liste2[0],liste2[1],liste2[4])
            remplire_case(liste[1],liste[2],liste[5])
            redessiner_piece(x,liste2[0],liste2[1]-75,1)
            plateau[liste[3]][liste[4]]=0
            for i in range(8):
                print(plateau[i])
            for i in range(6):
                liste.pop()
            for i in range(5):
                liste2.pop()
            promotion_ok.pop()
            penup()
            goto(-490,85)
            pendown()
            color(128,128,128)
            begin_fill()
            for i in range (4):
                forward(175)
                left(90)
            end_fill()
            remplire_en_gris()


#===============================================================================
# MOUVEMENT PION
#===============================================================================

def mouvement_pion_blanc(indi1,indi2):
    #si on veut avancer et que le pion n'a pas encore bouger
    if liste[3]==6 and liste[4]==indi2:
        #verifier si on avance de 1
        if liste[3]-1==indi1 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
        #verifie si on avance de 2
        elif liste[3]-2==indi1 and plateau[indi1+1][indi2]==0 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
    #si on veut avancer mais qu'il a deja bouger
    elif liste[4]==indi2:
        if liste[3]-1==indi1 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
    #manger a gauche
    elif liste[3]-1==indi1 and liste[4]-1==indi2 and plateau[indi1][indi2]!=0:
        mouvement_ok.append(1)
    #manger a droite
    elif liste[3]-1==indi1 and liste[4]+1==indi2 and plateau[indi1][indi2]!=0:
        mouvement_ok.append(1)

def mouvement_pion_noir(indi1,indi2):
    #si on veut avancer et que le pion n'a pas encore bouger
    if liste[3]==1 and liste[4]==indi2:
        #verifier si on avance de 1
        if liste[3]+1==indi1 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
        #verifie si on avance de 2
        elif liste[3]+2==indi1 and plateau[indi1-1][indi2]==0 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
    #si on veut avancer mais qu'il a deja bouger
    elif liste[4]==indi2:
        if liste[3]+1==indi1 and plateau[indi1][indi2]==0:
            mouvement_ok.append(1)
    #manger a gauche
    elif liste[3]+1==indi1 and liste[4]-1==indi2 and plateau[indi1][indi2]!=0:
        mouvement_ok.append(1)
    #manger a droite
    elif liste[3]+1==indi1 and liste[4]+1==indi2 and plateau[indi1][indi2]!=0:
        mouvement_ok.append(1)

#===============================================================================
# MOUVEMENT FOU
#===============================================================================

def mouvement_fou(indi1,indi2):
    #diagonale haut gauche
    if indi1==liste[3]-1 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    elif indi1==liste[3]-2 and indi2==liste[4]-2 and plateau[indi1+1][indi2+1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-3 and indi2==liste[4]-3 and plateau[indi1+1][indi2+1]==0 and plateau[indi1+2][indi2+2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-4 and indi2==liste[4]-4 and plateau[indi1+1][indi2+1]==0 and plateau[indi1+2][indi2+2]==0 and plateau[indi1+3][indi2+3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-5 and indi2==liste[4]-5 and plateau[indi1+1][indi2+1]==0 and plateau[indi1+2][indi2+2]==0 and plateau[indi1+3][indi2+3]==0:
        if plateau[indi1+4][indi2+4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-6 and indi2==liste[4]-6 and plateau[indi1+1][indi2+1]==0 and plateau[indi1+2][indi2+2]==0 and plateau[indi1+3][indi2+3]==0:
        if plateau[indi1+4][indi2+4]==0 and plateau[indi1+5][indi2+5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-7 and indi2==liste[4]-7 and plateau[indi1+1][indi2+1]==0 and plateau[indi1+2][indi2+2]==0 and plateau[indi1+3][indi2+3]==0:
        if plateau[indi1+4][indi2+4]==0 and plateau[indi1+5][indi2+5]==0 and plateau[indi1+6][indi2+6]==0:
            mouvement_ok.append(1)

    #diagonale haut droit
    if indi1==liste[3]-1 and indi2==liste[4]+1:
        mouvement_ok.append(1)
    elif indi1==liste[3]-2 and indi2==liste[4]+2 and plateau[indi1+1][indi2-1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-3 and indi2==liste[4]+3 and plateau[indi1+1][indi2-1]==0 and plateau[indi1+2][indi2-2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-4 and indi2==liste[4]+4 and plateau[indi1+1][indi2-1]==0 and plateau[indi1+2][indi2-2]==0 and plateau[indi1+3][indi2-3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-5 and indi2==liste[4]+5 and plateau[indi1+1][indi2-1]==0 and plateau[indi1+2][indi2-2]==0 and plateau[indi1+3][indi2-3]==0:
        if plateau[indi1+4][indi2-4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-6 and indi2==liste[4]+6 and plateau[indi1+1][indi2-1]==0 and plateau[indi1+2][indi2-2]==0 and plateau[indi1+3][indi2-3]==0:
        if plateau[indi1+4][indi2-4]==0 and plateau[indi1+5][indi2-5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-7 and indi2==liste[4]+7 and plateau[indi1+1][indi2-1]==0 and plateau[indi1+2][indi2-2]==0 and plateau[indi1+3][indi2-3]==0:
        if plateau[indi1+4][indi2-4]==0 and plateau[indi1+5][indi2-5]==0 and plateau[indi1+6][indi2-6]==0:
            mouvement_ok.append(1)

    #diagonale bas gauche
    if indi1==liste[3]+1 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    elif indi1==liste[3]+2 and indi2==liste[4]-2 and plateau[indi1-1][indi2+1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+3 and indi2==liste[4]-3 and plateau[indi1-1][indi2+1]==0 and plateau[indi1-2][indi2+2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+4 and indi2==liste[4]-4 and plateau[indi1-1][indi2+1]==0 and plateau[indi1-2][indi2+2]==0 and plateau[indi1-3][indi2+3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+5 and indi2==liste[4]-5 and plateau[indi1-1][indi2+1]==0 and plateau[indi1-2][indi2+2]==0 and plateau[indi1-3][indi2+3]==0:
        if plateau[indi1-4][indi2+4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+6 and indi2==liste[4]-6 and plateau[indi1-1][indi2+1]==0 and plateau[indi1-2][indi2+2]==0 and plateau[indi1-3][indi2+3]==0:
        if plateau[indi1-4][indi2+4]==0 and plateau[indi1-5][indi2+5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+7 and indi2==liste[4]-7 and plateau[indi1-1][indi2+1]==0 and plateau[indi1-2][indi2+2]==0 and plateau[indi1-3][indi2+3]==0:
        if plateau[indi1-4][indi2+4]==0 and plateau[indi1-5][indi2+5]==0 and plateau[indi1-6][indi+6]==0:
            mouvement_ok.append(1)

    #diagonale bas droit
    if indi1==liste[3]+1 and indi2==liste[4]+1:
        mouvement_ok.append(1)
    elif indi1==liste[3]+2 and indi2==liste[4]+2 and plateau[indi1-1][indi2-1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+3 and indi2==liste[4]+3 and plateau[indi1-1][indi2-1]==0 and plateau[indi1-2][indi2-2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+4 and indi2==liste[4]+4 and plateau[indi1-1][indi2-1]==0 and plateau[indi1-2][indi2-2]==0 and plateau[indi1-3][indi2-3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+5 and indi2==liste[4]+5 and plateau[indi1-1][indi2-1]==0 and plateau[indi1-2][indi2-2]==0 and plateau[indi1-3][indi2-3]==0:
        if plateau[indi1-4][indi2-4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+6 and indi2==liste[4]+6 and plateau[indi1-1][indi2-1]==0 and plateau[indi1-2][indi2-2]==0 and plateau[indi1-3][indi2-3]==0:
        if plateau[indi1-4][indi2-4]==0 and plateau[indi1-5][indi2-5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+7 and indi2==liste[4]+7 and plateau[indi1-1][indi2-1]==0 and plateau[indi1-2][indi2-2]==0 and plateau[indi1-3][indi2-3]==0:
        if plateau[indi1-4][indi2-4]==0 and plateau[indi1-5][indi2-5]==0 and plateau[indi1-6][indi-6]==0:
            mouvement_ok.append(1)

#===============================================================================
# MOUVEMENT TOUR
#===============================================================================
def mouvement_tour(indi1,indi2):

    #gauche
    if indi1==liste[3] and indi2==liste[4]-1:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-2 and plateau[indi1][indi2+1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-3 and plateau[indi1][indi2+1]==0 and plateau[indi1][indi2+2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-4 and plateau[indi1][indi2+1]==0 and plateau[indi1][indi2+2]==0 and plateau[indi1][indi2+3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-5 and plateau[indi1][indi2+1]==0 and plateau[indi1][indi2+2]==0 and plateau[indi1][indi2+3]==0:
        if plateau[indi1][indi2+4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-6 and plateau[indi1][indi2+1]==0 and plateau[indi1][indi2+2]==0 and plateau[indi1][indi2+3]==0:
        if plateau[indi1][indi2+4]==0 and plateau[indi1][indi2+5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]-7 and plateau[indi1][indi2+1]==0 and plateau[indi1][indi2+2]==0 and plateau[indi1][indi2+3]==0:
        if plateau[indi1][indi2+4]==0 and plateau[indi1][indi2+5]==0 and plateau[indi1][indi+6]==0:
            mouvement_ok.append(1)

    #droit
    if indi1==liste[3] and indi2==liste[4]+1:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+2 and plateau[indi1][indi2-1]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+3 and plateau[indi1][indi2-1]==0 and plateau[indi1][indi2-2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+4 and plateau[indi1][indi2-1]==0 and plateau[indi1][indi2-2]==0 and plateau[indi1][indi2-3]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+5 and plateau[indi1][indi2-1]==0 and plateau[indi1][indi2-2]==0 and plateau[indi1][indi2-3]==0:
        if plateau[indi1][indi2-4]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+6 and plateau[indi1][indi2-1]==0 and plateau[indi1][indi2-2]==0 and plateau[indi1][indi2-3]==0:
        if plateau[indi1][indi2-4]==0 and plateau[indi1][indi2-5]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3] and indi2==liste[4]+7 and plateau[indi1][indi2-1]==0 and plateau[indi1][indi2-2]==0 and plateau[indi1][indi2-3]==0:
        if plateau[indi1][indi2-4]==0 and plateau[indi1][indi2-5]==0 and plateau[indi1][indi-6]==0:
            mouvement_ok.append(1)

    #bas
    if indi1==liste[3]+1 and indi2==liste[4]:
        mouvement_ok.append(1)
    elif indi1==liste[3]+2 and indi2==liste[4] and plateau[indi1-1][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+3 and indi2==liste[4] and plateau[indi1-1][indi2]==0 and plateau[indi1-2][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+4 and indi2==liste[4] and plateau[indi1-1][indi2]==0 and plateau[indi1-2][indi2]==0 and plateau[indi1-3][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]+5 and indi2==liste[4] and plateau[indi1-1][indi2]==0 and plateau[indi1-2][indi2]==0 and plateau[indi1-3][indi2]==0:
        if plateau[indi1-4][indi2]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+6 and indi2==liste[4] and plateau[indi1-1][indi2]==0 and plateau[indi1-2][indi2]==0 and plateau[indi1-3][indi2]==0:
        if plateau[indi1-4][indi2]==0 and plateau[indi1-5][indi2]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]+7 and indi2==liste[4] and plateau[indi1-1][indi2]==0 and plateau[indi1-2][indi2]==0 and plateau[indi1-3][indi2]==0:
        if plateau[indi1-4][indi2]==0 and plateau[indi1-5][indi2]==0 and plateau[indi1-6][indi2]==0:
            mouvement_ok.append(1)

    #haut
    if indi1==liste[3]-1 and indi2==liste[4]:
        mouvement_ok.append(1)
    elif indi1==liste[3]-2 and indi2==liste[4] and plateau[indi1+1][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-3 and indi2==liste[4] and plateau[indi1+1][indi2]==0 and plateau[indi1+2][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-4 and indi2==liste[4] and plateau[indi1+1][indi2]==0 and plateau[indi1+2][indi2]==0 and plateau[indi1+3][indi2]==0:
        mouvement_ok.append(1)
    elif indi1==liste[3]-5 and indi2==liste[4] and plateau[indi1+1][indi2]==0 and plateau[indi1+2][indi2]==0 and plateau[indi1+3][indi2]==0:
        if plateau[indi1+4][indi2]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-6 and indi2==liste[4] and plateau[indi1+1][indi2]==0 and plateau[indi1+2][indi2]==0 and plateau[indi1+3][indi2]==0:
        if plateau[indi1+4][indi2]==0 and plateau[indi1+5][indi2]==0:
            mouvement_ok.append(1)
    elif indi1==liste[3]-7 and indi2==liste[4] and plateau[indi1+1][indi2]==0 and plateau[indi1+2][indi2]==0 and plateau[indi1+3][indi2]==0:
        if plateau[indi1+4][indi2]==0 and plateau[indi1+5][indi2]==0 and plateau[indi1+6][indi2]==0:
            mouvement_ok.append(1)
#===============================================================================
# MOUVEMENT CAVALIER
#===============================================================================
def mouvement_cavalier(indi1,indi2):
    #haut gauche
    if indi1==liste[3]-2 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    if indi1==liste[3]-1 and indi2==liste[4]-2:
        mouvement_ok.append(1)
    #haut droit
    if indi1==liste[3]-2 and indi2==liste[4]+1:
        mouvement_ok.append(1)
    if indi1==liste[3]-1 and indi2==liste[4]+2:
        mouvement_ok.append(1)
    #bas gauche
    if indi1==liste[3]+2 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    if indi1==liste[3]+1 and indi2==liste[4]-2:
        mouvement_ok.append(1)
    #bas droit
    if indi1==liste[3]+2 and indi2==liste[4]+1:
        mouvement_ok.append(1)
    if indi1==liste[3]+1 and indi2==liste[4]+2:
        mouvement_ok.append(1)
#===============================================================================
# MOUVEMENT DAME
#===============================================================================
def mouvement_dame(indi1,indi2):
    mouvement_fou(indi1,indi2)
    mouvement_tour(indi1,indi2)

#===============================================================================
# MOUVEMENT ROI
#===============================================================================
def mouvement_roi(indi1,indi2):

    #haut gauche
    if indi1==liste[3]-1 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    #haut milieu
    if indi1==liste[3]-1 and indi2==liste[4]:
        mouvement_ok.append(1)
    #haut droit
    if indi1==liste[3]-1 and indi2==liste[4]+1:
        mouvement_ok.append(1)
    #milieu gauche
    if indi1==liste[3] and indi2==liste[4]-1:
        mouvement_ok.append(1)
    #milieu droit
    if indi1==liste[3] and indi2==liste[4]+1:
        mouvement_ok.append(1)
    #bas gauche
    if indi1==liste[3]+1 and indi2==liste[4]-1:
        mouvement_ok.append(1)
    #bas milieu
    if indi1==liste[3]+1 and indi2==liste[4]:
        mouvement_ok.append(1)
    #bas droit
    if indi1==liste[3]+1 and indi2==liste[4]+1:
        mouvement_ok.append(1)



#===============================================================================
#    ASPECT GRAPHIQUE
#===============================================================================

def dessiner_plateau():
    #dessine le plateau avec les couleurs
    penup()
    goto(-300,300)
    pendown()
    right(90)
    x=-300
    y=300
    for k in range(4):
        for i in range(4):
            begin_fill()
            color(234,183,151)
            for n in range(4):
                forward(75)
                left(90)
            end_fill()
            x=x+75
            goto(x,y)
            color(106,60,32)
            begin_fill()
            for n in range(4):
                forward(75)
                left(90)
            end_fill()
            x=x+75
            goto(x,y)
        penup()
        x=-300
        y=y-75
        goto(x,y)
        pendown()
        for i in range(4):
            begin_fill()
            color(106,60,32)
            for n in range(4):
                forward(75)
                left(90)
            end_fill()
            x=x+75
            goto(x,y)
            color(234,183,151)
            begin_fill()
            for n in range(4):
                forward(75)
                left(90)
            end_fill()
            x=x+75
            goto(x,y)
        penup()
        x=-300
        y=y-75
        goto(x,y)
        pendown()


def dessiner_pieces():
    #dessine les pieces a leur places
    color(0,0,0)
    penup()
    y=222
    for i in range(2):
        tour(-298,y,55)
        cavalier(-223,y,55)
        fou(-148,y,55)
        dame(-73,y,55)
        roi(2,y,55)
        fou(77,y,55)
        cavalier(154,y,55)
        tour(229,y,55)
        y=-303
        color(255,255,255)
    x=-298
    color(0,0,0)
    for i in range(8):
        pion(x,147,55)
        x=x+75
    x=-298
    color(255,255,255)
    for i in range(8):
        pion(x,-228,55)
        x=x+75

def remplire_case(x,y,couleur):
    #permet d'effacer une piece lorsque celle si change de case
    penup()
    goto(x,y)
    if couleur==1:
        color(106,60,32)

    if couleur==2:
        color(234,183,151)
    pendown()
    begin_fill()
    for n in range(4):
        forward(75)
        left(90)
    end_fill()

def redessiner_piece(nombre,x,y,promotion):
    #dessine la piece sur sa nouvelle case avec la bonne couleur
    penup()
    x=x+2
    y=y-3
    color(255,255,255)
    if nombre%2==1:
        color(0,0,0)

    if nombre==101 or nombre==103 or nombre==102 or nombre==104 or nombre==106 or nombre ==105:
        tour(x,y,55)
    if nombre==3 or nombre==4:
        cavalier(x,y,55)
    if nombre==5 or nombre==6:
        fou(x,y,55)
    if nombre==7 or nombre==8:
        dame(x,y,55)
    if nombre==9 or nombre ==10:
        roi(x,y,55)
    if nombre==11 or nombre == 12:
        pion(x,y,55)

def afficher_cases():
    color(128,1,254)
    x=-312
    y=330
    z=97
    nombre=8
    for k in range (8):
        penup()
        y=y-75
        goto(x,y)
        pendown()
        write(nombre, font=('Arial', 12))
        nombre-=1
    y=-316
    x=-340
    for k in range (8):
        x=x+75
        lettre=chr(z)
        penup()
        goto(x,y)
        pendown()
        write(lettre, font=('Arial', 12))
        z+=1
    penup()
    goto(325,-30)
    pendown()
    write("Jeu echec", font=('Arial', 30))


#===============================================================================
# REGLE ET MOUVEMENT
#===============================================================================

def enregistrer_piece(coorx,coory,indi1,indi2,couleur_case):
    liste.append(plateau[indi1][indi2])
    liste.append(coorx)
    liste.append(coory)
    liste.append(indi1)
    liste.append(indi2)
    liste.append(couleur_case)

def grand_rook(coorx,coory,indi1,indi2,couleur_case):
    remplire_case(liste[1],liste[2],liste[5])
    remplire_case(coorx,coory,couleur_case)
    redessiner_piece(liste[0],coorx+150,coory-75,0)
    redessiner_piece(plateau[indi1][indi2],coorx+225,coory-75,0)
    if joueur1[-1]==0:
        plateau[7][0]=0
        plateau[7][4]=0
        plateau[7][2]=10
        plateau[7][3]=102
        rook_blanc_gauche.append(1)
        rook_blanc_droit.append(1)
    else:
        plateau[0][0]=0
        plateau[0][4]=0
        plateau[0][2]=9
        plateau[0][3]=101
        rook_noir_gauche.append(1)
        rook_noir_droit.append(1)
    for i in range(8):
        print(plateau[i])

def petit_rook(coorx,coory,indi1,indi2,couleur_case):
    remplire_case(liste[1],liste[2],liste[5])
    remplire_case(coorx,coory,couleur_case)
    redessiner_piece(liste[0],coorx-75,coory-75,0)
    redessiner_piece(plateau[indi1][indi2],coorx-150,coory-75,0)
    if joueur1[-1]==0:
        plateau[7][7]=0
        plateau[7][4]=0
        plateau[7][6]=10
        plateau[7][5]=104
        rook_blanc_gauche.append(1)
        rook_blanc_droit.append(1)
    else:
        plateau[0][7]=0
        plateau[0][4]=0
        plateau[0][6]=9
        plateau[0][5]=103
        rook_noir_droit.append(1)
        rook_noir_gauche.append(1)
    for i in range(8):
        print(plateau[i])

def manger(coorx,coory,indi1,indi2,couleur_case):
    remplire_case(liste[1],liste[2],liste[5])
    remplire_case(coorx,coory,couleur_case)
    redessiner_piece(liste[0],coorx,coory-75,0)
    temp=plateau[liste[3]][liste[4]]
    plateau[liste[3]][liste[4]]=0
    plateau[indi1][indi2]=temp
    for i in range(8):
        print(plateau[i])
    if liste[0]==10:
        rook_blanc_gauche.append(1)
        rook_blanc_droit.append(1)
    if liste[0]==102:
        rook_blanc_gauche.append(1)
    if liste[0]==104:
        rook_blanc_droit.append(1)
    if liste[0]==9:
        rook_noir_gauche.append(1)
        rook_noir_droit.append(1)
    if liste[0]==101:
        rook_noir_gauche.append(1)
    if liste[0]==103:
        rook_noir_droit.append(1)

def bouger(coorx,coory,indi1,indi2,couleur_case):
    remplire_case(liste[1],liste[2],liste[5])
    redessiner_piece(liste[0],coorx,coory-75,0)
    temp=plateau[liste[3]][liste[4]]
    plateau[liste[3]][liste[4]]=plateau[indi1][indi2]
    plateau[indi1][indi2]=temp
    for i in range(8):
        print(plateau[i])
    if liste[0]==10:
        rook_blanc_gauche.append(1)
        rook_blanc_droit.append(1)
    if liste[0]==102 :
        rook_blanc_gauche.append(1)
    if liste[0]==104:
        rook_blanc_droit.append(1)
    if liste[0]==9:
        rook_noir_gauche.append(1)
        rook_noir_droit.append(1)
    if liste[0]==101:
        rook_noir_gauche.append(1)
    if liste[0]==103:
        rook_noir_droit.append(1)

def promotion():

    penup()
    pensize(5)
    goto(-330,75)
    pendown()
    right(90)
    for i in range(4):
        forward(150)
        left(90)
    forward(75)
    left(90)
    forward(150)
    left(90)
    forward(75)
    left(90)
    forward(75)
    left(90)
    forward(150)
    left(90)
    pensize(1)
    penup()
    tour(-478,-5,55)
    fou(-402,-5,55)
    dame(-478,-80,55)
    cavalier(-403,-80,55)
    promotion_ok.append(1)


def connaitre_coordonner(indi1,indi2):
    #ligne 1
    if indi1==0 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(225)
    if indi1==0 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(225)
    if indi1==0 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(225)
    if indi1==0 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(225)
    if indi1==0 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(225)
    if indi1==0 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(225)
    if indi1==0 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(225)
    if indi1==0 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(225)
    #ligne2
    if indi1==1 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(150)
    if indi1==1 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(150)
    if indi1==1 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(150)
    if indi1==1 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(150)
    if indi1==1 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(150)
    if indi1==1 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(150)
    if indi1==1 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(150)
    if indi1==1 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(150)
    #LIGNE 3
    if indi1==2 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(75)
    if indi1==2 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(75)
    if indi1==2 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(75)
    if indi1==2 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(75)
    if indi1==2 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(75)
    if indi1==2 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(75)
    if indi1==2 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(75)
    if indi1==2 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(75)
    #LIGNE 4
    if indi1==3 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(0)
    if indi1==3 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(0)
    if indi1==3 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(0)
    if indi1==3 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(0)
    if indi1==3 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(0)
    if indi1==3 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(0)
    if indi1==3 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(0)
    if indi1==3 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(0)
    #LIGNE 5
    if indi1==4 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(-75)
    if indi1==4 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(-75)
    if indi1==4 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(-75)
    if indi1==4 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(-75)
    if indi1==4 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(-75)
    if indi1==4 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(-75)
    if indi1==4 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(-75)
    if indi1==4 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(-75)
    #LIGNE 6
    if indi1==5 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(-150)
    if indi1==5 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(-150)
    if indi1==5 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(-150)
    if indi1==5 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(-150)
    if indi1==5 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(-150)
    if indi1==5 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(-150)
    if indi1==5 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(-150)
    if indi1==5 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(-150)
    #LIGNE 7
    if indi1==6 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(-225)
    if indi1==6 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(-225)
    if indi1==6 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(-225)
    if indi1==6 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(-225)
    if indi1==6 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(-225)
    if indi1==6 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(-225)
    if indi1==6 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(-225)
    if indi1==6 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(-225)
    #LIGNE 8
    if indi1==7 and indi2==0:
        cordonnee.append(-300)
        cordonnee.append(-300)
    if indi1==7 and indi2==1:
        cordonnee.append(-225)
        cordonnee.append(-300)
    if indi1==7 and indi2==2:
        cordonnee.append(-150)
        cordonnee.append(-300)
    if indi1==7 and indi2==3:
        cordonnee.append(-75)
        cordonnee.append(-300)
    if indi1==7 and indi2==4:
        cordonnee.append(0)
        cordonnee.append(-300)
    if indi1==7 and indi2==5:
        cordonnee.append(75)
        cordonnee.append(-300)
    if indi1==7 and indi2==6:
        cordonnee.append(150)
        cordonnee.append(-300)
    if indi1==7 and indi2==7:
        cordonnee.append(225)
        cordonnee.append(-300)


def nombre_de_verre(indi1,indi2):
    if plateau[indi1][indi2]==11 or plateau[indi1][indi2]==12:
        penup()
        print (indi1)
        print(indi2)
        goto(-550,150)
        pendown()
        color(128,1,254)
    if plateau[indi1][indi2]==101 or plateau[indi1][indi2]==103 or plateau[indi1][indi2]==102 or plateau[indi1][indi2]==104:
        penup()
        goto(-550,150)
        pendown()
        color(128,1,254)
    if plateau[indi1][indi2]==3 or plateau[indi1][indi2]==5 or plateau[indi1][indi2]==4 or plateau[indi1][indi2]==6:
        penup()
        goto(-550,150)
        pendown()
        color(128,1,254)
    if plateau[indi1][indi2]==8 or plateau[indi1][indi2]==7:
        penup()
        goto(-550,150)
        pendown()
        color(128,1,254)

def remplire_en_gris():
    penup()
    color(128,128,128)
    goto(-600,175)
    pendown()
    begin_fill()
    goto(-600,100)
    goto(-350,100)
    goto(-350,175)
    goto(-600,175)
    end_fill()


#===============================================================================
# Verifie si echec et mat ou si echec
#===============================================================================

def echec_noir():
    for i in range(3):
        liste.pop()
    for i in range (8):
        for j in range (8):
            if plateau[i][j]==9:
                indi1=i
                indi2=j
    for z in range (8):
        for x in range (8):
            #la piece est blanc
            if plateau[z][x]%2==0 and plateau[z][x]!=0:
                liste.append(z)
                liste.append(x)
                if plateau[z][x]==8:
                    mouvement_dame(indi1,indi2)
                if plateau[z][x]==12:
                    mouvement_pion_blanc(indi1,indi2)
                if plateau[z][x]==4:
                    mouvement_cavalier(indi1,indi2)
                if plateau[z][x]==102 or plateau[z][x]==104 or plateau[z][x]==106:
                    mouvement_tour(indi1,indi2)
                if plateau[z][x]==6:
                    mouvement_fou(indi1,indi2)
                if plateau[z][x]==8:
                    mouvement_dame(indi1,indi2)
                liste.pop()
                liste.pop()
    if mouvement_ok!=[]:
        #couleur orange
        color(200,0,0)
        connaitre_coordonner(indi1,indi2)
        penup()
        roi(cordonnee[0]+2,cordonnee[1]-3,55)
        pendown()
        cordonnee.pop()
        cordonnee.pop()
        echec_des_noir.append(1)

    for i in range(len(mouvement_ok)):
        mouvement_ok.pop()

def retirer_echec_noir():
    for i in range (8):
        for j in range (8):
            if plateau[i][j]==9:
                indi1=i
                indi2=j
    color(0,0,0)
    connaitre_coordonner(indi1,indi2)
    penup()
    roi(cordonnee[0]+2,cordonnee[1]-3,55)
    pendown()







#===============================================================================
# PROGRAMME PRINCIPALE
#===============================================================================

def mouvement(coorx,coory,indi1,indi2,couleur_case):
    stop.append(1)

    #c'est au joeur blanc de jouer
    if joueur1[-1]==0:

        #pour le rook des blancs
        if len(liste)!=0 and echec_des_noir==[]:
            if plateau[liste[3]][liste[4]]==10 and plateau[indi1][indi2]==102 or plateau[indi1][indi2]==104:
                #grand rook
                if indi1==7 and indi2==0 and plateau[7][1]==0 and plateau[7][2]==0 and plateau[7][3]==0 and rook_blanc_gauche==[]:
                    grand_rook(coorx,coory,indi1,indi2,couleur_case)
                    echec_noir()
                    for i in range(len(liste)):
                        liste.pop()
                    joueur1.append(1)
                #petit rook
                if indi1==7 and indi2==7 and plateau[7][5]==0 and plateau[7][6]==0 and rook_blanc_droit==[]:
                    petit_rook(coorx,coory,indi1,indi2,couleur_case)
                    echec_noir()
                    for i in range(len(liste)):
                        liste.pop()
                    joueur1.append(1)

        #promotion de pieces
        if len(liste)!=0 and plateau[liste[3]][liste[4]]==12 and indi1==0 :
            mouvement_pion_blanc(indi1,indi2)
            if mouvement_ok!=[]:
                piece_promu_blanc.append(1)
                liste2.append(coorx)
                liste2.append(coory)
                liste2.append(indi1)
                liste2.append(indi2)
                liste2.append(couleur_case)
                color(255,255,255)
                nombre_de_verre(indi1,indi2)
                promotion()
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                joueur1.append(1)

        #select piece meme couleur
        elif len(liste)!=0 and plateau[indi1][indi2]!=0 and liste[0]%2==plateau[indi1][indi2]%2:
                for i in range(6):
                    liste.pop()
                enregistrer_piece(coorx,coory,indi1,indi2,couleur_case)

        #permet de manger une piece
        elif len(liste)!=0 and plateau[indi1][indi2]!=0:
            if plateau[liste[3]][liste[4]]==12:
                mouvement_pion_blanc(indi1,indi2)
            if plateau[liste[3]][liste[4]]==6:
                mouvement_fou(indi1,indi2)
            if plateau[liste[3]][liste[4]]==102 or plateau[liste[3]][liste[4]]==104 or plateau[liste[3]][liste[4]]==106:
                mouvement_tour(indi1,indi2)
            if plateau[liste[3]][liste[4]]==4:
                mouvement_cavalier(indi1,indi2)
            if plateau[liste[3]][liste[4]]==8:
                mouvement_dame(indi1,indi2)
            if plateau[liste[3]][liste[4]]==10:
                mouvement_roi(indi1,indi2)
            if mouvement_ok!=[]:
                remplire_en_gris()
                nombre_de_verre(indi1,indi2)
                manger(coorx,coory,indi1,indi2,couleur_case)
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                echec_noir()
                for i in range(len(liste)):
                    liste.pop()
                joueur1.append(1)

        #si deuxime case est vide
        elif len(liste)!=0:
            if plateau[liste[3]][liste[4]]==12:
                mouvement_pion_blanc(indi1,indi2)
            if plateau[liste[3]][liste[4]]==6:
                mouvement_fou(indi1,indi2)
            if plateau[liste[3]][liste[4]]==102 or plateau[liste[3]][liste[4]]==104 or plateau[liste[3]][liste[4]]==106:
                mouvement_tour(indi1,indi2)
            if plateau[liste[3]][liste[4]]==4:
                mouvement_cavalier(indi1,indi2)
            if plateau[liste[3]][liste[4]]==8:
                mouvement_dame(indi1,indi2)
            if plateau[liste[3]][liste[4]]==10:
                mouvement_roi(indi1,indi2)
            if mouvement_ok!=[]:
                remplire_en_gris()
                bouger(coorx,coory,indi1,indi2,couleur_case)
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                echec_noir()
                for i in range(len(liste)):
                    liste.pop()
                joueur1.append(1)

        #permet de sauvegarder la case cliquer lorsque c'est le premier clique si elle a une piece dessus
        elif len(liste)==0 and plateau[indi1][indi2]!=0 and plateau[indi1][indi2]%2==0:
            enregistrer_piece(coorx,coory,indi1,indi2,couleur_case)

    #====================================================================================================================

    #c'est au joueur noir de jouer
    if joueur1[-1]==1:

        #pour rook noir
        if len(liste)!=0:
            if plateau[liste[3]][liste[4]]==9 and plateau[indi1][indi2]==103 or plateau[indi1][indi2]==101:
                #grand rook
                if indi1==0 and indi2==0 and plateau[0][1]==0 and plateau[0][2]==0 and plateau[0][3]==0 and rook_noir_gauche==[]:
                    grand_rook(coorx,coory,indi1,indi2,couleur_case)
                    retirer_echec_noir()
                    joueur1.append(0)

                #petit rook
                if indi1==0 and indi2==7 and plateau[0][5]==0 and plateau[0][6]==0 and rook_noir_droit==[]:
                    petit_rook(coorx,coory,indi1,indi2,couleur_case)
                    retirer_echec_noir()
                    joueur1.append(0)


        #PROMOTION NOIR
        if len(liste)!=0 and plateau[liste[3]][liste[4]]==11 and indi1==7 :
            mouvement_pion_noir(indi1,indi2)
            if mouvement_ok!=[]:
                piece_promu_noir.append(1)
                liste2.append(coorx)
                liste2.append(coory)
                liste2.append(indi1)
                liste2.append(indi2)
                liste2.append(couleur_case)
                color(0,0,0)
                promotion()
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                retirer_echec_noir()
                remplire_en_gris()
                joueur1.append(0)

        #select piece meme couleur
        elif len(liste)!=0 and plateau[indi1][indi2]!=0 and liste[0]%2==plateau[indi1][indi2]%2:
                for i in range(6):
                    liste.pop()
                enregistrer_piece(coorx,coory,indi1,indi2,couleur_case)

        #permet de manger une piece
        elif len(liste)!=0 and plateau[indi1][indi2]!=0:
            if plateau[liste[3]][liste[4]]==11:
                mouvement_pion_noir(indi1,indi2)
            if plateau[liste[3]][liste[4]]==5:
                mouvement_fou(indi1,indi2)
            if plateau[liste[3]][liste[4]]==101 or plateau[liste[3]][liste[4]]==103 or plateau[liste[3]][liste[4]]==105:
                mouvement_tour(indi1,indi2)
            if plateau[liste[3]][liste[4]]==3:
                mouvement_cavalier(indi1,indi2)
            if plateau[liste[3]][liste[4]]==7:
                mouvement_dame(indi1,indi2)
            if plateau[liste[3]][liste[4]]==9:
                mouvement_roi(indi1,indi2)
            if mouvement_ok!=[]:
                remplire_en_gris()
                nombre_de_verre(indi1,indi2)
                manger(coorx,coory,indi1,indi2,couleur_case)
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                for i in range(len(liste)):
                    liste.pop()
                retirer_echec_noir()
                joueur1.append(0)

        #si deuxime case est vide
        elif len(liste)!=0:
            if plateau[liste[3]][liste[4]]==11:
                mouvement_pion_noir(indi1,indi2)
                print(mouvement_ok)
            if plateau[liste[3]][liste[4]]==101 or plateau[liste[3]][liste[4]]==103 or plateau[liste[3]][liste[4]]==105:
                mouvement_tour(indi1,indi2)
            if plateau[liste[3]][liste[4]]==3:
                mouvement_cavalier(indi1,indi2)
            if plateau[liste[3]][liste[4]]==5:
                mouvement_fou(indi1,indi2)
            if plateau[liste[3]][liste[4]]==7:
                mouvement_dame(indi1,indi2)
            if plateau[liste[3]][liste[4]]==9:
                mouvement_roi(indi1,indi2)
            if mouvement_ok!=[]:
                remplire_en_gris()
                bouger(coorx,coory,indi1,indi2,couleur_case)
                joueur1.append(0)
                for i in range(len(mouvement_ok)):
                    mouvement_ok.pop()
                for i in range(len(liste)):
                    liste.pop()
                retirer_echec_noir()

        #permet de sauvegarder la case cliquer lorsque c'est le premier clique si elle a une piece dessus
        elif len(liste)==0 and plateau[indi1][indi2]!=0 and plateau[indi1][indi2]%2==1:
            enregistrer_piece(coorx,coory,indi1,indi2,couleur_case)

    stop.pop()


#turtle.setup(1500,700,0,0)
turtle.setup(600,600,600,50)
turtle.bgcolor("grey")
speed(0)
colormode(255)
dessiner_plateau()
dessiner_pieces()
afficher_cases()
onscreenclick(cliquer_gauche,1)
listen()


plateau =  [[101,3,5,7,9,5,3,103],
            [11,11,11,11,11,11,11,11],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0],
            [12,12,12,12,12,12,12,12],
            [102,4,6,8,10,6,4,104]]

done()







