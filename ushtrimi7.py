class A:
    numri = 20
    def nr(self):
        return f"Numri {self.numri} eshte qift"
    
class B(A):
    pass

b = B()
print(b.numri)
print(b.nr())


class AA:
    numri1 = 12
    numri2 = 4

class BB(AA):
    def shuma(self):
        return f"Shuma e numrit {self.numri1} dhe numrit {self.numri2} eshte {self.numri1 + self.numri2}"
    
class CC(AA):
    def zbritja(self):
        return f"Zbritja e numrit {self.numri1} dhe numrit {self.numri2} eshte {self.numri1 - self.numri2}"

class DD(AA):
    def shumezimi(self):
        return f"Shumezimi i numrit {self.numri1} dhe numrit {self.numri2} eshte {self.numri1 * self.numri2}"
    
class EE(AA):
    def pjestimi(self):
        return f"Pjestimi i numrit {self.numri1} dhe numrit {self.numri2} eshte {self.numri1 / self.numri2}"
    
b = BB()
print(b.shuma())
c = CC()
print(c.zbritja())
d = DD()
print(d.shumezimi())
e = EE()
print(e.pjestimi())


class AB:
    numri1 = 100
    numri2 = 200
    def matematika(self):
        print(self.numri1 + self.numri2)

class BC(AB):
    numri3 = 300
    numri4 = 400
    def matematika2(self):
        print(self.numri3 * self.numri4)

bc = BC()
print(bc.numri1)
print(bc.numri2)
bc.matematika()
print(bc.numri3)
print(bc.numri4)
bc.matematika2()


class ABC:
    def __init__(self, emri):
        self.emri = emri
    
class BBA(ABC):
    def __init__(self,  emri, mbiemri):
        super().__init__(emri)
        self.mbiemri = mbiemri

b = BBA("Endi", "Hyseni")
print(b.emri)
print(b.mbiemri)