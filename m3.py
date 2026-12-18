class Time:
    def __init__(self, soat, minut, sekund):
        self.soat=soat
        self.minut=minut
        self.sekund=sekund
    def getSoat(self):
        return self.soat
    def getMinut(self):
        return self.minut
    def getSekund(self):
        return self.sekund
    def setSoat(self, soat):
        self.soat=soat
    def setMinut(self, minut):
        self.minut=minut
    def setSekund(self, sekund):
        self.sekund=sekund
    def setTime(self, soat, minut, sekund):
        self.soat=soat
        self.minut=minut
        self.sekund=sekund
    def toString(self):
        return f"""{self.soat:02d}:{self.minut:02d}:{self.sekund:02d}"""
    def nextSecond(self):
        self.sekund+=1
        if self.sekund>59:
            self.sekund=0
            self.minut+=1
            if self.minut>59:
                self.minut=0
                self.soat+=1
                if self.soat>23:
                    self.soat=0
        return self
    def previousSekund(self):
        self.sekund-=1
        if self.sekund<0:
            self.sekund=59
            self.minut-=1
            if self.minut <0:
                self.minut=59
                self.soat-=1
                if self.soat<0:
                    self.soat=23
        return self
    
k=Time(23,59,59)
print(k.getSekund())