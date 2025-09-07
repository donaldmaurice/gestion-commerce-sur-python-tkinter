import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import datetime

# ------------------- Données en mémoire ------------------- #
produits = []  # chaque produit = {nom, image, prix, qte}
commandes = []  # chaque commande = {nom, image, prix, qte, client}
clients = []
notifications = []
corbeille = []
chiffre_affaires = 0

# ------------------- Fonctions Utilitaires ------------------- #
def ajouter_notification(msg):
    notifications.append(f"{datetime.datetime.now().strftime('%H:%M:%S')} - {msg}")

def sauvegarder_txt(nom_fichier, contenu):
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(contenu)
    ajouter_notification(f"Fichier sauvegardé: {nom_fichier}")

# ------------------- Application principale ------------------- #
class ECommerceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestion E-Commerce")
        self.geometry("1200x700")
        self.configure(bg="#f4f6f9")
        self.current_user = None
        self.show_login()

    # ------------------- LOGIN ------------------- #
    def show_login(self):
        for w in self.winfo_children():
            w.destroy()
        frame = tk.Frame(self, bg="orange", bd=5, relief="groove")
        frame.place(relx=0.5, rely=0.5, anchor="center", width=600, height=300)

        tk.Label(frame, text="Connexion a logiciel gestion des commerce", font=("courier new", 15, "bold"), bg="orange").pack(pady=20)
        tk.Label(frame, text="Utilisateur", bg="white").pack()
        entry_user = tk.Entry(frame)
        entry_user.pack(pady=5)
        tk.Label(frame, text="Mot de passe", bg="white").pack()
        entry_pass = tk.Entry(frame, show="*")
        entry_pass.pack(pady=5)

        def login():
            if entry_user.get() == "silvio" and entry_pass.get() == "silvio2025":
                self.current_user = "silvio"
                ajouter_notification("Connexion réussie ✅")
                self.show_dashboard()
            else:
                messagebox.showerror("Erreur", "Identifiants invalides")

        tk.Button(frame, text="Se connecter", command=login, bg="#3498db", fg="white").pack(pady=20)

    # ------------------- DASHBOARD ------------------- #
    def show_dashboard(self):
        for w in self.winfo_children():
            w.destroy()

        menu = tk.Frame(self, bg="#2c3e50", width=200)
        menu.pack(side="left", fill="y")

        def add_menu_btn(text, cmd):
            tk.Button(menu, text=text, bg="#34495e", fg="white", relief="flat", command=cmd).pack(fill="x", pady=2)

        add_menu_btn("Produits en stock", self.show_produits)
        add_menu_btn("Commandes", self.show_commandes)
        add_menu_btn("Clients", self.show_clients)
        add_menu_btn("Chiffre d'affaires", self.show_ca)
        add_menu_btn("Notifications", self.show_notifications)
        add_menu_btn("Corbeille", self.show_corbeille)
        add_menu_btn("Chat", self.show_chat)
        add_menu_btn("Téléchargements", self.show_downloads)
        add_menu_btn("Logout", self.show_login)

        self.main_frame = tk.Frame(self, bg="#ecf0f1")
        self.main_frame.pack(expand=True, fill="both")

    # ------------------- PRODUITS ------------------- #
    def show_produits(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Produits en stock", font=("courier new", 30, "bold"), bg="#ecf0f1").pack(pady=10)

        tree = ttk.Treeview(self.main_frame, columns=("Nom", "Image", "Prix", "Quantité"), show="headings")
        for col in ("Nom", "Image", "Prix", "Quantité"):
            tree.heading(col, text=col)
        tree.pack(expand=True, fill="both", pady=10)

        def refresh():
            for row in tree.get_children():
                tree.delete(row)
            for p in produits:
                tree.insert("", "end", values=(p["nom"], os.path.basename(p["image"]), p["prix"], p["qte"]))

        def add_product():
            top = tk.Toplevel(self)
            top.title("Ajouter un produit")
            tk.Label(top, text="Nom:").pack()
            e_nom = tk.Entry(top)
            e_nom.pack()
            tk.Label(top, text="Prix:").pack()
            e_prix = tk.Entry(top)
            e_prix.pack()
            tk.Label(top, text="Quantité:").pack()
            e_qte = tk.Entry(top)
            e_qte.pack()

            def browse():
                return filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg")])

            img_path = tk.StringVar()
            tk.Button(top, text="Parcourir image", command=lambda: img_path.set(browse())).pack(pady=5)

            def save():
                try:
                    produits.append({"nom": e_nom.get(), "prix": float(e_prix.get()), "qte": int(e_qte.get()), "image": img_path.get()})
                    ajouter_notification(f"Produit ajouté: {e_nom.get()}")
                    refresh()
                    top.destroy()
                except:
                    messagebox.showerror("Erreur", "Entrées invalides")

            tk.Button(top, text="Enregistrer", command=save).pack(pady=10)

        tk.Button(self.main_frame, text="Ajouter un produit", command=add_product, bg="#27ae60", fg="white").pack(pady=5)
        refresh()

    # ------------------- COMMANDES ------------------- #
    def show_commandes(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Commandes", font=("courier new", 16, "bold"), bg="#ecf0f1").pack(pady=10)

        tree = ttk.Treeview(self.main_frame, columns=("Produit", "Image", "Prix", "Quantité", "Client"), show="headings")
        for col in ("Produit", "Image", "Prix", "Quantité", "Client"):
            tree.heading(col, text=col)
        tree.pack(expand=True, fill="both", pady=10)

        def refresh():
            for row in tree.get_children():
                tree.delete(row)
            for c in commandes:
                tree.insert("", "end", values=(c["nom"], os.path.basename(c["image"]), c["prix"], c["qte"], c["client"]))

        def add_commande():
            top = tk.Toplevel(self)
            top.title("Nouvelle commande")
            tk.Label(top, text="Nom produit:").pack()
            e_nom = tk.Entry(top)
            e_nom.pack()
            tk.Label(top, text="Quantité:").pack()
            e_qte = tk.Entry(top)
            e_qte.pack()
            tk.Label(top, text="Client:").pack()
            e_client = tk.Entry(top)
            e_client.pack()

            def save():
                global chiffre_affaires
                nom = e_nom.get()
                qte = int(e_qte.get())
                client = e_client.get()
                prod = next((p for p in produits if p["nom"] == nom), None)
                if not prod:
                    messagebox.showerror("Erreur", "Produit introuvable en stock")
                    ajouter_notification("Erreur commande: produit introuvable")
                    return
                if prod["qte"] < qte:
                    messagebox.showerror("Erreur", "Stock insuffisant")
                    ajouter_notification("Erreur commande: stock insuffisant")
                    return
                prod["qte"] -= qte
                total = prod["prix"] * qte
                chiffre_affaires += total
                commandes.append({"nom": prod["nom"], "image": prod["image"], "prix": prod["prix"], "qte": qte, "client": client})
                clients.append({"nom": client, "produit": prod["nom"]})
                ajouter_notification(f"Commande ajoutée: {client} - {qte} {nom}")
                refresh()
                top.destroy()

            tk.Button(top, text="Valider", command=save).pack(pady=10)

        tk.Button(self.main_frame, text="Ajouter commande", command=add_commande, bg="#27ae60", fg="white").pack(pady=5)
        refresh()

    # ------------------- CLIENTS ------------------- #
    def show_clients(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Clients actifs", font=("courier new", 16, "bold"), bg="#ecf0f1").pack(pady=10)
        tree = ttk.Treeview(self.main_frame, columns=("Nom Client", "Produit"), show="headings")
        for col in ("Nom Client", "Produit"):
            tree.heading(col, text=col)
        tree.pack(expand=True, fill="both", pady=10)
        for c in clients:
            tree.insert("", "end", values=(c["nom"], c["produit"]))

    # ------------------- CHIFFRE D'AFFAIRES ------------------- #
    def show_ca(self):
        self.clear_main()
        tk.Label(self.main_frame, text=f"Chiffre d'affaires total: {chiffre_affaires} Ar", font=("Arial", 16, "bold"), bg="#ecf0f1").pack(pady=20)
        tk.Button(self.main_frame, text="Exporter en TXT", command=lambda: sauvegarder_txt("ca.txt", f"Chiffre d'affaires: {chiffre_affaires} Ar"), bg="#3498db", fg="white").pack()

    # ------------------- NOTIFICATIONS ------------------- #
    def show_notifications(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Notifications", font=("Arial", 16, "bold"), bg="#ecf0f1").pack(pady=10)
        listbox = tk.Listbox(self.main_frame, width=100, height=20)
        listbox.pack(pady=10)
        for n in notifications:
            listbox.insert(tk.END, n)

    # ------------------- CORBEILLE ------------------- #
    def show_corbeille(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Corbeille", font=("courier new", 16, "bold"), bg="#ecf0f1").pack(pady=10)
        tree = ttk.Treeview(self.main_frame, columns=("Type", "Nom"), show="headings")
        for col in ("Type", "Nom"):
            tree.heading(col, text=col)
        tree.pack(expand=True, fill="both", pady=10)
        for c in corbeille:
            tree.insert("", "end", values=(c["type"], c["nom"]))

    # ------------------- CHAT ------------------- #
    def show_chat(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Chat", font=("Arial", 16, "bold"), bg="#ecf0f1").pack(pady=10)
        text_area = tk.Text(self.main_frame, height=20)
        text_area.pack(pady=5, fill="both", expand=True)
        entry = tk.Entry(self.main_frame)
        entry.pack(fill="x", pady=5)

        def envoyer():
            q = entry.get().strip()
            if not q: return
            text_area.insert(tk.END, f"Vous: {q}\n")
            if "bonjour" in q.lower():
                r = "Bonjour ! Comment puis-je vous aider ?"
            elif "prix" in q.lower():
                r = "Tous les prix sont en Ariary."
            else:
                r = "Je n'ai pas compris, désolé."
            text_area.insert(tk.END, f"Bot: {r}\n")
            entry.delete(0, tk.END)

        tk.Button(self.main_frame, text="Envoyer", command=envoyer, bg="#3498db", fg="white").pack()

    # ------------------- TÉLÉCHARGEMENTS ------------------- #
    def show_downloads(self):
        self.clear_main()
        tk.Label(self.main_frame, text="Téléchargements disponibles", font=("courier new", 16, "bold"), bg="#ecf0f1").pack(pady=10)
        files = [f for f in os.listdir('.') if f.endswith('.txt')]
        for f in files:
            tk.Label(self.main_frame, text=f"📄 {f}", bg="#ecf0f1").pack(anchor="w")

    # ------------------- UTILS ------------------- #
    def clear_main(self):
        for w in self.main_frame.winfo_children():
            w.destroy()

# ------------------- LANCEMENT ------------------- #
if __name__ == "__main__":
    app = ECommerceApp()
    app.mainloop()
