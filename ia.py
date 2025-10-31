import customtkinter as ctk


def reponse_ia(message_utilisateur):
    reponses ={
    "bonjour": "Bonjour, comment puis-je vous aider ?",
    "comment ca va?": "Je suis un petit programme, à tout moment je vais bien.",
    "quel est ton nom?": "Je m'appelle Dersax IA.",
    "tu peux m'aider à comprendre python": "Bien sûr, je te conseille de toujours pratiquer et de t'intéresser aux certificats gratuits en ligne.",
    "merci": "Je t'en prie.",
    "passe une bonne journée": "Merci, pareil à toi et prends bien soin de toi.",
    "c'est quoi une variable?": "Une variable est un conteneur nommé pour stocker une valeur, comme un nombre ou du texte.",
    "qu'est ce qu'un algorithme?": "C'est une séquence d'étapes claires et non ambiguës pour résoudre un problème ou effectuer une tâche.",
    "comment tu fonctionnes?": "Je fonctionne en comparant votre message à des questions prédéfinies pour trouver la réponse la plus appropriée.",
    "c'est quoi le print en python?": "La fonction 'print()' est utilisée pour afficher du texte ou des valeurs dans la console.",
    "comment corriger une erreur?": "Pour corriger une erreur, il faut d'abord lire attentivement le message d'erreur et comprendre la ligne où elle se produit. C'est l'étape du déboguage !",
    "salut": "Salut ! Quoi de neuf dans le monde de la programmation ?",
    "quelle heure est-il?": "Je suis un programme, je n'ai pas d'horloge interne, mais vous pouvez consulter celle de votre système !",
    "c'est quoi une boucle?": "Une boucle permet de répéter un bloc de code plusieurs fois, comme 'for' ou 'while' en Python.",
    "qui t'a créé?": "J'ai été programmé par Maxime.",
    "au revoir": "Au revoir ! N'hésitez pas à revenir si vous avez d'autres questions."
}
    return reponses.get(message_utilisateur.lower(), "Désolé, je ne comprends pas votre question.")

def message_ia(event=None):
    message_saisi = espace_message_utilisateur.get() 
    
    if message_saisi.strip() != "":
        espace.configure(state="normal")
        espace.insert("end", f"Vous: {message_saisi}\n", "user")
        reponse = reponse_ia(message_saisi)
        espace.insert("end", f"IA: {reponse}\n", "ia")
        espace.configure(state="disabled")
        espace.see("end")
        espace_message_utilisateur.delete(0, "end")


app = ctk.CTk()
app.geometry("400x700")
app.title("Messagerie IA")

header = ctk.CTkLabel(app, text="PETITE MESSAGERIE BASEE SUR LES BIBLIOTHEQUES", font=("arial", 16, "bold"))
header.pack(pady=10)

espace = ctk.CTkTextbox(app, height=400, state="disabled")
espace.tag_config("user", foreground="blue") 
espace.tag_config("ia", foreground="green")
espace.pack(pady=10, padx=10, fill="both", expand=True)

message_utilisateur_frame = ctk.CTkFrame(app) 
message_utilisateur_frame.pack(pady=10, padx=10, fill="x")

espace_message_utilisateur = ctk.CTkEntry(message_utilisateur_frame, placeholder_text="Bonjour, je suis disponible pour vous écouter.", width=300)
espace_message_utilisateur.pack(side="left", padx=5, fill="x", expand=True)

button = ctk.CTkButton(message_utilisateur_frame, text="Envoyer", command=message_ia)
button.pack(side="left", padx=5)

app.bind("<Return>", message_ia) 
app.mainloop()