class Ekipi:
    def __init__(self, ekipi, vitikampion, kapiteni, trajneri):
        self.ekipi = ekipi
        self.vitikampion = vitikampion
        self.kapiteni = kapiteni
        self.trajneri = trajneri

    def info(self):
        print(f"{self.ekipi} fitoi Champions League ne vitin {self.vitikampion}, me kapitenin {self.kapiteni} dhe trajneri {self.trajneri}.")
    
s1 = Ekipi("Barcelona", 2015, "Messi", "Xavi")
s1.info()

s2 = Ekipi("Real Madrid", 2018, "Ramos", "Zidane")
s2.info()

s3 = Ekipi("Liverpool", 2019, "Henderson", "Klopp")
s3.info()

class Libri:
    def __init__(self, autori, titulli, faqet):
        self.autori = autori
        self.titulli = titulli
        self.faqet = faqet

    def info(self):
        print(f"Autori i librit {self.titulli} eshte {self.autori} dhe libri ka {self.faqet} faqe.")

s1 = Libri("Ismail Kadare", "Prilli i thyer", 328)
s1.info()

s2 = Libri("Ismail Kadare", "Keshtjella", 432)
s2.info()

s3 = Libri("It", "Steven King", 1245)
s3.info()

class Student:
    def __init__(self, studenti, fakulteti, drejtimi, lenda, nota):
        self.studenti = studenti
        self.fakulteti = fakulteti
        self.drejtimi = drejtimi
        self.lenda = lenda
        self.nota = nota

    def info(self):
        print(f"{self.studenti} eshte student i fakultetit {self.fakulteti}, drejtimi {self.drejtimi}.")

    def info_lenda(self):
        print(f"{self.studenti} ne lenden {self.lenda} ka marre noten {self.nota}.")

s1 = Student("Leoniti", "UBT", "TIK", "Kodim", 5)
s1.info()
s1.info_lenda()
