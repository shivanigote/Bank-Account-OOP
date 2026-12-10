class complex:
    def __init__(self,real,img):
        self.img=img
        self.real=real

    def shownumber(self):
        print(self.real,"i+",self.img,"j")

    def __add__(self,com2):
         newreal=self.real + com2.real
         newimg=self.img + com2.img
         return complex(newreal,newimg)

    def __sub__(self,com2):
          newreal=self.real - com2.real
          newimg=self.img - com2.img
          return complex(newreal,newimg)

    def __mul__(self,com2):
              newreal=self.real * com2.real
              newimg=self.img * com2.img
              return complex(newreal,newimg)

    
    def __truediv__(self,com2):
              newreal=self.real / com2.real
              newimg=self.img / com2.img
              return complex(newreal,newimg)

    
    def __mod__(self,com2):
          newreal=self.real % com2.real
          newimg=self.img % com2.img
          return complex(newreal,newimg)

com1=complex(3,7)
com1.shownumber()

com2=complex(8,21)
com2.shownumber()

com3=com1+com2
com3.shownumber()

com3=com1-com2
com3.shownumber()

com3=com1/com2
com3.shownumber()

com3=com1%com2
com3.shownumber()