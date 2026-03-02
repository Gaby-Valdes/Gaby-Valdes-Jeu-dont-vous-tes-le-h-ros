class Finales:
    def __init__(self,id_final,titre,hero,mechant,description,type_final):
        self.id_final = id_final
        self.titre = titre
        self.hero = hero
        self.mechant = mechant
        self.description = description
        self.type_final = type_final             # final = "victoire", "défaite", "Neutre"
        
    def afficher_resume(self):
        return f"{self.id_final} {self.titre} ({self.hero}) ({self.mechant}) : {self.type_final}"

    def afficher_details(self):
        return f"{self.id_final} {self.titre} ({self.hero}) ({self.mechant}) ({self.description}) : {self.type_final} "
    
    def resultat(self):
        return self.type_final
    
    

if __name__ == "__main__":
        f = Finales(1, "Homelander", "Strange", "Hero enfermé dans une boucle temporelle", "Défaite")
        print(f.resultat())


    

        pass