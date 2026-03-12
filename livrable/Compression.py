#gen arbre :
# documents texte
# ==> dictionnaire des nombre d'occurence
# ==> liste des occurence triée dans l'ordre croissant
# ==> document texte avec le nombre de caractere different et pour chaque le nombre d'apparition
#






#       ---OUVERTURE ET LECTURE---
def init(nom):
    text_path = "Proj631\\miniproj1\\docs\\donnees\\"+ nom +".txt"
    path_list = text_path.split("donnees")
    filename = path_list[1].split(".")[0]
    text_path_freq = "Proj631\\miniproj1\\docs\\donnees\\freq"+filename+"_freq.txt"
    text_path_bin = "Proj631\\miniproj1\\docs\\donnees\\dat"+filename+"_data.dat"
    return text_path, path_list, filename, text_path_freq ,text_path_bin

text_path, path_list, filename,text_path_freq,text_path_bin = init("textesimple")

with open(text_path, "r") as fichier: 
    texttxt = fichier.read()

dico_nb_occurence = {}

for c in texttxt:
    if c in dico_nb_occurence:
        dico_nb_occurence[c] = dico_nb_occurence[c]+1
    elif c not in  []:
        dico_nb_occurence[c] = 1


dico_nb_occurence_copy = dico_nb_occurence.copy() #pour le print() à la fin

#       ---TRIE DANS UNE LISTE PAR ORDRE CROISSANT DU NOMBRE D'OCCURENCE---

lst_ordre = []

for i in range(len(dico_nb_occurence)):
    mini = 1000000
    for clef in dico_nb_occurence:
        
        if dico_nb_occurence[clef]<mini or (dico_nb_occurence[clef]==mini and (ord(clef)<ord(miniclef))):
            mini = dico_nb_occurence[clef]
            miniclef = clef
        
    lst_ordre.append([miniclef,mini])
    dico_nb_occurence[miniclef] = 1000001


#           ---ECRITURE DU FICHIER FREQUENCE---

taille = len(lst_ordre)


with open(text_path_freq, "w") as fichier: 
    fichier.write(str(taille)+"\n")
    for i in range(taille):
        fichier.write(lst_ordre[i][0] + '_' + str(lst_ordre[i][1])+"\n")

#       ---UTILISATION POUR LA CONSTRUCTION DU GRAPHE---


class Node:
    def __init__(self, label, value, left_child = None, right_child = None):
        self.label = label
        self.value = value
        self.left_child = left_child   
        self.right_child = right_child   

class Rtree:
    def __init__(self,root,):
        self.root = root

def trouver_min(list_rtree):
    mini = list_rtree[0]
    mini_index = 0
    for i in range(len(list_rtree)):
        if list_rtree[i].root.value < mini.root.value:
            mini = list_rtree[i]
            mini_index = i
    return mini,mini_index

tab_node = []
tab_tree = []

for e in lst_ordre:
    tab_node.append(Node(e[0],e[1]))

for n in tab_node:
    tab_tree.append(Rtree(n))

nb_arbre = len(tab_tree)

while nb_arbre > 1:
    # trouver les deux min 
    # suppr les arbre des min de la liste des arbre
    # créer un noeud avec la somme des deux val qui a comme fils ces deux min
    # creer un arbre a partir de ce nouveau noeud 
    # l'ajouter à la liste
    # actualiser le compteur des arbre

    t1,t1_index = trouver_min(tab_tree)
    tab_tree.pop(t1_index)
    t2,t2_index = trouver_min(tab_tree)
    tab_tree.pop(t2_index)
    t = Rtree(Node(t1.root.label+"_"+t2.root.label,t1.root.value+t2.root.value,t1.root,t2.root))
    tab_tree.append(t)
    nb_arbre -= 1

arbre = tab_tree[0]
noeud_fin = tab_tree[0].root

#       --- GRAPHE ==> TRADUCTION ---

def make_translate_table(Node,chemin):
    translate_table = {Node.label : chemin}

    if Node.right_child != None:
        translate_table_right = make_translate_table(Node.right_child,chemin + "1")
        translate_table.update(translate_table_right)

    if Node.left_child != None:
        translate_table_left = make_translate_table(Node.left_child,chemin + "0")
        translate_table.update(translate_table_left)
    
    return(translate_table)

table = make_translate_table(noeud_fin,"")
table_char = {}
for clef in table:
    if len(clef)<2:
        #print(clef)
        table_char[clef] = table[clef]

#           --- TRADUCTION DECOUPAGE CONVERSION ET ECRITURE ---

def paquets(chaine,taille_paquet): 
    '''
    Docstring for paquets : paquets découpe une longue chaine de caractere chaine 
    et renvoie une liste de chaine de caractere regrouper selon la taille de chaque paquets taille_paquets

    Attention des caractere peuvent etre perdu si elle n'est pas multiple
    
    :param chaine: str 
    :param taille_paquet: int
    '''

    liste_octet = []
    while len(chaine)>taille_paquet-1:
        liste_tempo = []
        string = ""
        for i in range(taille_paquet):
            char = chaine[i-taille_paquet]
            string += char
        
        if string[0] == "0":
            string = '0'+'b'+ string[1]+string[2]+string[3]+string[4]+string[5]+string[6]+string[7]
        if string == "0b0000000":
            string = "0b0"

        liste_tempo.append(string)
        chaine = chaine[:-8]
        liste_octet = liste_tempo + liste_octet
    return liste_octet

translate_text = ""

for c in texttxt:
    if c in table_char:
        translate_text = translate_text + table_char[c]

### complément plus premier octet taille du doc
len_tr_txt = len(translate_text)
translate_text = translate_text + "0"*(8-(len_tr_txt%8))



blist=[]
tab_test = []
for s in paquets(translate_text,8):
    tab_test.append(s)
    blist.append(int(s, 2))

with open(text_path_bin, "wb") as f:
    #print(blist)
    f.write(bytes(blist))



#       --- BONUS : PRINT()---

if True:
    print(texttxt)
    print(dico_nb_occurence_copy)
    print(lst_ordre)
    print('table charactere code')
    print(table_char)
    print(translate_text)
    print(tab_test)
    print(len_tr_txt)
    print(len(translate_text))
    print(blist)
    print(bytes(blist))
    pass



