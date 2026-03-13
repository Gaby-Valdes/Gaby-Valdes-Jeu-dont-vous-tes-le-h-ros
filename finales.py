class Finales:
    DEFAITE = 'Defaite'
    VICTOIRE = "Victoire"
    NEUTRE = "Neutre"

    def __init__(self,id_final,titre,hero,mechant,description,type_final):
        self.id_final = id_final
        self.titre = titre
        self.hero = hero
        self.mechant = mechant
        self.description = description
        self.type_final = type_final    
        
    def afficher_resume(self):
        return f"{self.id_final} {self.titre} ({self.hero}) ({self.mechant}) : {self.type_final}"

    def afficher_details(self):
        return f"{self.id_final} {self.titre} ({self.hero}) ({self.mechant}) {self.description} : {self.type_final} "
    
    def resultat(self):
        return self.type_final
    
type_final = [
    Finales(1, "Prison temporelle", "Homelander", "Strange",
            "Héros enfermé dans une boucle temporelle", Finales.DEFAITE),

    Finales(2, "Mort héroïque", "Homelander", "Thanos",
            "Il charge Thanos et est désintégré", Finales.DEFAITE),

    Finales(3, "Effacement", "Homelander", "Thanos",
            "Thanos claque des doigts et il disparaît", Finales.DEFAITE),

    Finales(4, "Victoire instable", "Homelander", "Thanos",
            "Il brise le Gant mais reste une menace", Finales.VICTOIRE),

    Finales(5, "Thanos gagne", "Batman", "Thanos",
            "Batman agit trop tard", Finales.DEFAITE),

    Finales(6, "Sacrifice", "Batman", "Thanos",
            "Batman se sacrifie pour sauver le monde", Finales.NEUTRE),

    Finales(7, "Victoire propre", "Batman", "Thanos",
            "Batman neutralise Thanos et survit", Finales.VICTOIRE),

    Finales(8, "Retour instable", "Luffy", "Thanos",
            "Luffy est renvoyé dans son univers", Finales.NEUTRE),

    Finales(9, "Gear ultime", "Luffy", "Thanos",
            "Luffy brise le Gant et gagne", Finales.VICTOIRE)
]

def final_id(id_recherche):
    for fin in type_final:
        if fin.id_final == id_recherche:
            return fin
        
if __name__ == "__main__":
    f = final_id()  
    if f:
        print(f.afficher_details())
    else:
        print("Final introuvable")
