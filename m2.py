class Rectangle:
    def __init__(self, height, width):
        self.height=height
        self.width=width
    def get_height(self):
        return self.height
    def set_height(self, boyi):
        self.height=boyi
    def get_width(self):
        return self.width
    def set_width(self, eni):
        self.width=eni
    def get_area(self):
        return self.width*self.height
    def get_perimeter(self):
        return (self.height+self.width)*2
    def get_info(self):
        return f"""Bo'yi: {self.height}
Eni: {self.width}
Yuzasi: {self.get_area()}
Perimeteri: {self.get_perimeter()}"""
item=Rectangle(10, 5)
print(item.get_info())