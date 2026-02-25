import tkinter as tk 



fenetre = tk.Tk()
fenetre.title("Algorithme Shuting-yard")
tk.Label(fenetre, text="Expression mathématique").pack()
champ_expression = tk.Entry(fenetre).pack()

fenetre.mainloop()
