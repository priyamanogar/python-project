class Fruits:
    def apple(self):
          pass
    def Mango(self):
          pass
class fruitcolor(Fruits):
    def apple(self):
          print("Apple color is red")
    def mango(self):
         print("Mango color is yellow")
ob=fruitcolor()
ob.apple() 
ob.mango()

# ex  program for abstract
class Light:
     def star(self):
           pass
     def moon(self):
            pass
class Lighttheme(Light):
      def star(self):
          print("Star look like a star shape")
      def moon(self):
           print("Moon look like a me")
ob=Lighttheme()
ob.star()
ob.moon()