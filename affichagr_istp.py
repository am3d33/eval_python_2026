import tkinter as tk
from tkinter import messagebox
fenetre = tk.Tk()
fenetre.title("Simple GUI Application")      
fenetre.geometry("400x400")  # Set the window size
fenetre.configure(bg="#979797")  # Set the background color
fenetre.resizable(True,True)  # Disable window resizing
#label 
lable = tk.Label(fenetre, text="saisie val")
lable.pack(pady=10)
#texte box nom 
entry_nom  = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_nom)
entry.pack(pady=10)
#texte box prenom
entry_prenom = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_prenom)
entry.pack(pady=10)
#texte box email
entry_email = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_email)
entry.pack(pady=10)
#texte box telephone
entry_telephone = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_telephone)
entry.pack(pady=10)
#texte box adresse
entry_adresse = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_adresse)
entry.pack(pady=10)






#button
def on_button_click():
    
    messagebox.showinfo("info saisit"," nom : " + entry_nom.get()+" prenom : "+entry_prenom.get()+" email : " + entry_email.get()+" telephone : "+ entry_telephone.get()+" adresse : "+ entry_adresse.get() )
    
button_enregistre = tk.Button(fenetre, text="Enregistrer", command=on_button_click)
button_enregistre.pack(pady=10)    
button_recheche = tk.Button(fenetre, text="Rechercher", command=on_button_click)
button_recheche.pack(pady=10)   
button_nettoyer = tk.Button(fenetre, text="Nettoyer", command=on_button_click)
button_nettoyer.pack(pady=10)   


fenetre.mainloop()
