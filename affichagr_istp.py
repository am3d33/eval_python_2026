
 
import tkinter as tk
from tkinter import messagebox  as ms
from panda_data_istp import *

 
# fonc boutttt
def calculer():
    
   return   
 
 
def enregistrer_devis():
   return
 
 
FICHIER_CLIENTS = "clients.xlsx"
COLONNES_CLIENT = ["Raison sociale", "Adresse", "Code postal", "Téléphone","SIRET", "Nom représentant", "Prénom représentant"]


def enregistrer_client():
   # recup ce qui est tapé dans chaque case
   raison = e_raison.get()
   adresse = e_adresse.get()
   cp = e_cp.get()
   tel = e_tel.get()
   siret = e_siret.get()
   nom = e_nom.get()
   prenom = e_prenom.get()

   # verif champs vides
   if raison == "" or adresse == "" or cp == "" or tel == "" or siret == "" or nom == "" or prenom == "":
      ms.showwarning("Champ vide", "Il faut remplir tous les champs", parent=fen_client)
      return

   # teste open fichier avec ty catch exepet 
   try:
      open(FICHIER_CLIENTS).close()
   except FileNotFoundError:
      initialiser_excel(FICHIER_CLIENTS, COLONNES_CLIENT)

   # verif client deja la : SIRET
   if valeur_existe_excel(FICHIER_CLIENTS, "SIRET", siret):
      ms.showerror("Client existant", "Un client avec le SIRET " + siret + " existe déjà", parent=fen_client)
      return False
   # verif client deja la : nom ET prenom sur la meme ligne
   if deux_valeurs_existe_excel(FICHIER_CLIENTS, "Nom représentant", nom, "Prénom représentant", prenom):
      ms.showerror("Client existant", "Un client " + nom + " " + prenom + " existe déjà", parent=fen_client)
      return False
   # verif client deja la : telephone
   if valeur_existe_excel(FICHIER_CLIENTS, "Téléphone", tel):
      ms.showerror("Client existant", "Un client avec le téléphone " + tel + " existe déjà", parent=fen_client)
      return False
        

   # ajout dans l'excel
   if ajouter_ligne_excel(FICHIER_CLIENTS, [raison, adresse, cp, tel, siret, nom, prenom]):
      ms.showinfo("OK", "Client enregistré", parent=fen_client)
      fen_client.destroy()
   else:
      ms.showerror("Erreur", "Problème lors de l'enregistrement", parent=fen_client)


# page nouv cilent
def ouvrir_page_client():
   
   global fen_client,e_raison,e_adresse,e_cp, e_tel,e_siret,e_nom,e_prenom
   fen_client = tk.Toplevel(root)
   fen_client.title("Nouveau client")
   tk.Label(fen_client, text="Raison sociale").grid(row=0, column=0, sticky="w", padx=5, pady=2)
   e_raison = tk.Entry(fen_client, width=30)
   e_raison.grid(row=0, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="Adresse").grid(row=1, column=0, sticky="w", padx=5, pady=2)
   e_adresse = tk.Entry(fen_client, width=30)
   e_adresse.grid(row=1, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="Code postal").grid(row=2, column=0, sticky="w", padx=5, pady=2)
   e_cp = tk.Entry(fen_client, width=30)
   e_cp.grid(row=2, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="Téléphone").grid(row=3, column=0, sticky="w", padx=5, pady=2)
   e_tel = tk.Entry(fen_client, width=30)
   e_tel.grid(row=3, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="SIRET").grid(row=4, column=0, sticky="w", padx=5, pady=2)
   e_siret = tk.Entry(fen_client, width=30)
   e_siret.grid(row=4, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="Nom représentant").grid(row=5, column=0, sticky="w", padx=5, pady=2)
   e_nom = tk.Entry(fen_client, width=30)
   e_nom.grid(row=5, column=1, padx=5, pady=2)
   tk.Label(fen_client, text="Prénom représentant").grid(row=6, column=0, sticky="w", padx=5, pady=2)
   e_prenom = tk.Entry(fen_client, width=30)
   e_prenom.grid(row=6, column=1, padx=5, pady=2)
   tk.Button(fen_client, text="Enregistrer client", command=enregistrer_client).grid(row=7, column=0, columnspan=2, pady=5)
   
 
# page_dev
root = tk.Tk()
root.title("Saisie des devis")
 
var_forme, var_matiere, var_lame = tk.StringVar(), tk.StringVar(), tk.StringVar()
 
tk.Label(root, text="Client").grid(row=0, column=0, sticky="w", padx=5, pady=2)
tk.Entry(root).grid(row=0, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Forme").grid(row=1, column=0, sticky="w", padx=5, pady=2)
tk.OptionMenu(root, var_forme, "A", "B", "C").grid(row=1, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Dimension (mm)").grid(row=2, column=0, sticky="w", padx=5, pady=2)
tk.Entry(root).grid(row=2, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Matière").grid(row=3, column=0, sticky="w", padx=5, pady=2)
tk.OptionMenu(root, var_matiere, "Al", "Or", "Ga", "In").grid(row=3, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Lame coupe").grid(row=4, column=0, sticky="w", padx=5, pady=2)
tk.OptionMenu(root, var_lame, "fect", "alu", "carb").grid(row=4, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Quantité").grid(row=5, column=0, sticky="w", padx=5, pady=2)
tk.Entry(root).grid(row=5, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Remise %").grid(row=6, column=0, sticky="w", padx=5, pady=2)
tk.Entry(root).grid(row=6, column=1, sticky="ew", padx=5, pady=2)
tk.Label(root, text="Total :").grid( row=7, column=0, columnspan=2, pady=5)
tk.Button(root, text="Calculer", command=calculer).grid(row=8, column=0, pady=5)
tk.Button(root, text="Enregistrer devis", command=enregistrer_devis).grid(row=8, column=1, pady=5)
tk.Button(root, text="Nouveau client", command=ouvrir_page_client).grid(row=9, column=0, columnspan=2, pady=5)
 
root.mainloop()
 