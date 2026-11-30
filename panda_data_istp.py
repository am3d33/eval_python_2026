#panda_data_istp
#fonction pour  modifier un fichier exel 
import pandas as pd


#
# entrée('teste.xlsx', ['A', 'B', 'C'])
def initialiser_excel(nom_fichiee, liste):
    df_excel = pd.DataFrame(columns=liste)
    #index rajoute des numero a cotée  sur chaque ligne et c'est moche
    df_excel.to_excel(nom_fichiee, index=False)
    print('Fichier', nom_fichiee, 'créé avec les colonne :', liste)
    return True

#ajout 'logiquee'
# entrée('teste.xlsx', ['A', 'B', 'C'])
def ajouter_ligne_excel(nom_fichiee , liste):
    df_excel = pd.read_excel(nom_fichiee, dtype=object)
    #tout est bien en plmace ????
    if len(liste) != df_excel.shape[1]:
        print('err taile list :', len(liste), 'mobre de collonne :',
              df_excel.shape[1])
        return False

    numero_ligne = df_excel.shape[0]
    df_excel.loc[numero_ligne] = liste
    df_excel.to_excel(nom_fichiee, index=False)
    return True

#modifi exel
# entrée('teste.xlsx', 5,['A', 'B', 'C'])
def modifier_ligne_excel(nom_fichiee, numero_ligne, liste):
    df_excel = pd.read_excel(nom_fichiee, dtype=object)

     #tout est bien en plmace ????
    if len(liste) != df_excel.shape[1]:
        print('err taile list :', len(liste), 'mobre de collonne :',
                df_excel.shape[1])
        return False
    #num linge verif
    if numero_ligne < 0 or numero_ligne >= df_excel.shape[0]:
        print('err linge:', numero_ligne, "pas la ")     
        return False
    df_excel.loc[numero_ligne] = liste
    df_excel.to_excel(nom_fichiee, index=False)
    return True 


#lit ligne
#entréé('teste.xlsx', 4)
def lire_ligne_excel(nom_fichier, numero_ligne):
    df_excel = pd.read_excel(nom_fichier, dtype=object)

    #num linge verif
    if numero_ligne < 0 or numero_ligne >= df_excel.shape[0]:
        print('err linge:', numero_ligne, "pas la ")     
        return False

    liste = []
    #shape permet de grardeer uniquement  le nombre de colonne 
    for index in range(df_excel.shape[1]):
        liste.append(df_excel.iloc[numero_ligne, index])
    return liste

def test_comp_exel(nomfichiee_teste="teste"):

    initialiser_excel(nomfichiee_teste + ".xlsx", ["microcontroleur","prix","os","provenance"])
    input("teste  init ralister apuiiller sur entrée")
    
    ajouter_ligne_excel(nomfichiee_teste + ".xlsx", ['arduino', '5,6€', 'bearmethal','italie'])
    ajouter_ligne_excel(nomfichiee_teste + ".xlsx", ['esp_32', '8,6€', 'esspessif','usa'])
    ajouter_ligne_excel(nomfichiee_teste + ".xlsx", ['orange pi ', '5À€', 'LINUX','CHINA'])
    ajouter_ligne_excel(nomfichiee_teste + ".xlsx", ['arduino', '5,6€', 'bearmethal','italie'])
    ajouter_ligne_excel(nomfichiee_teste + ".xlsx", ['arduino', '5,6€', 'bearmethal','italie'])    
    input("teste  ajout ligne apuiiller sur entrée")
    
    modifier_ligne_excel(nomfichiee_teste + ".xlsx", 4, ['MICROPYTHON BOARD ', '8,6€', 'MICROPYTHON','usa'])
    input("teste  modif ligne apuiiller sur entrée")
        
    ligne = lire_ligne_excel(nomfichiee_teste + ".xlsx", 0)
    print('Ligne lue :', ligne)
    input("teste  lire ligne apuiiller sur entrée et fin des teste")
        
test_comp_exel( )