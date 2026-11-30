import tkinter as tk
from tkinter import messagebox
fenetre = tk.Tk()
fenetre.title("Simple GUI Application")      
fenetre.geometry("400x800")  # Set the window size
fenetre.configure(bg="#AA008B")  # Set the background color
fenetre.resizable(True, False)  # Disable window resizing
#label 
lable = tk.Label(fenetre, text="saisie val")
lable.pack(pady=10)
#texte box
entry_sainsie = tk.StringVar()
entry = tk.Entry(fenetre, textvariable=entry_sainsie)
entry.pack(pady=10)

#list box 
listbox = tk.Listbox(fenetre) 
listbox.configure(bg="#865E1D")
listbox.insert(1, "maj")




listbox.insert(2, "min")
listbox.insert(3, "compter")
listbox.pack(pady=5)



#button
def on_button_click():
    text = entry_sainsie.get()
    action = listbox.get(listbox.curselection())
    if action == "maj":
        messagebox.showinfo("Information", text.upper())
    elif action == "min":
        messagebox.showinfo("Information", text.lower())
    elif action == "compter":
        messagebox.showinfo("Information", f"Le texte contient {len(text)} caractères.")   
    elif action == None:
        messagebox.showwarning("Warning", "Veuillez sélectionner une action dans la liste.")         
    
    
button = tk.Button(fenetre, text="Click Me", command=on_button_click)
button.pack(pady=10)    



fenetre.mainloop()
