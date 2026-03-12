text_path = "Proj631\\miniproj1\\docs\\donnees\\extraitalice.txt"
path_list = text_path.split("donnees")
filename = path_list[1].split(".")[0]
text_path_freq = "Proj631\\miniproj1\\docs\\donnees\\freq"+filename+"_freq.txt"
text_path_bin = "Proj631\\miniproj1\\docs\\donnees\\dat"+filename+"_data.dat"

with open(text_path_freq, "r") as fichier: 
    texttxt = fichier.readlines()

#print(texttxt)
nb_val = texttxt[0]

lst_ordre = []
for i in range(1,1+int(nb_val)):
    if texttxt[i][0] == "_":
        lst_ordre.append([texttxt[i][0] , int(  (texttxt[i].split("_"))[2]  )])
        pass
    else:
        #print((texttxt[i].split("_"))[1])
        lst_ordre.append([texttxt[i][0] , int(  (texttxt[i].split("_"))[1]  )])

#print(lst_ordre)


#### recuperation de l'arbre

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

#print(table_char)

### fin de la recuperation de l'arbre
t_bin = {}
for clevis in table_char:

    t_bin[table_char[clevis]] = clevis

#print(t_bin)


with open(text_path_bin, "rb") as fichier: 
    texttxt = fichier.read()

#print(texttxt)
#print(texttxt[0])
txt_atraduire = ""
test_tab = []
test_tab_bin = []
for e in texttxt:
    if e != texttxt[0]:
        #print(e)
        #test_tab.append(e)

        chaine = (str(bin(e)).split("b"))[1]
        #test_tab.append(chaine)
        chaine = "0"*(8-len(chaine)) + chaine
        #test_tab_bin.append(chaine)
        
        txt_atraduire = txt_atraduire + chaine
#
#print(txt_atraduire)
#print(test_tab)
#print(test_tab_bin)
#print(txt_atraduire)

def trad(txt,doc):
    translation = ""
    waiting = ""
    for i in range(len(txt)):
        waiting = waiting + txt[i]
        if waiting in doc:
            translation = translation + doc[waiting]
            waiting = ""
    
    return translation


print(trad(txt_atraduire,t_bin))
