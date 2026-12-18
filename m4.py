class Date:
    def __init__(self, kun, oy, yil):
        self.kun=kun
        self.oy=oy
        self.yil=yil
    def getKun(self):
        return self.kun
    def getOy(self):
        return self.oy
    def getYil(self):
        return self.yil
    def setKun(self, kun):
        self.kun=kun
    def setOy(self, oy):
        self.oy=oy
    def setYil(self, yil):
        self.yil=yil
    def setDate(self, kun, oy, yil):
        self.getKun(kun)
        self.getOy(oy)
        self.getYil(yil)
    def toString(self):
        return f"{self.kun}/{self.oy}/{self.yil}"
    def __str__(self):
        return f"{self.kun}/{self.oy}/{self.yil}"

data=Date(18,12,2026)
print(data.toString())
print(data)