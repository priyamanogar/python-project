class Travel:
    def ooty(self):
        print("beautiful view point")
    def chocolate(self):
        print("famous")
class day(Travel):
   def time(self):
       print( "6 am to 9 pm ")
class hotel(day):
   def foodquality(self):
     print("good")
ob=hotel()
ob.ooty()
ob.chocolate()
ob.time()

