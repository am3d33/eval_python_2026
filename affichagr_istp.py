
 
import tkinter as tk
from tkinter import messagebox  as ms

 
# fonc boutttt
def calculer():
    
    return
   
 
 
def enregistrer_devis():
   return
 
 
def enregistrer_client():
   return    

# page nouv cilent
def ouvrir_page_client():
    fen = tk.Toplevel(root)
    fen.title("Nouveau client")
    tk.Label(fen, text="Raison sociale").grid(row=0, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=0, column=1, padx=5, pady=2)
    tk.Label(fen, text="Adresse").grid(row=1, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=1, column=1, padx=5, pady=2)
    tk.Label(fen, text="Code postal").grid(row=2, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=2, column=1, padx=5, pady=2)
    tk.Label(fen, text="Téléphone").grid(row=3, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=3, column=1, padx=5, pady=2)
    tk.Label(fen, text="SIRET").grid(row=4, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=4, column=1, padx=5, pady=2)
    tk.Label(fen, text="Nom représentant").grid(row=5, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=5, column=1, padx=5, pady=2)
    tk.Label(fen, text="Prénom représentant").grid(row=6, column=0, sticky="w", padx=5, pady=2)
    tk.Entry(fen, width=30).grid(row=6, column=1, padx=5, pady=2)
    tk.Button(fen,text="Enregistrer client", command=enregistrer_client).grid(row=7, column=0, columnspan=2, pady=5)     
   
 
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
 