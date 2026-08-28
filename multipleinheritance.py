class Parrot:
     def Sound(self):
          print("Chatter and Squawk")
     def colors(self):
           print("Brightgreen")
class Peacock:
     def Food(self):
              print("Seeds")
class Birds(Parrot,Peacock):
     def Look(self):
              print("Look like  very pretty")
     def  Feathers(self):
               print("Feels like soft" )             
ob=Birds()
ob.Sound()
ob.colors()
ob.Food()
ob.Look()
ob.Feathers()