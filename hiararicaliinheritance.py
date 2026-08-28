class Travel:
    def ooty(self):
        print("beautiful view point")
    def chocolate(self):
        print("famous")
class Day(Travel):
   def time(self):
       print( "6 am to 9 pm ")
class Hotel(Travel):
   def foodquality(self):
     print("good")
ob1=Travel()
ob1=Travel()
ob2=Day()
ob3=Hotel()
ob1.ooty()
ob1.chocolate()
ob2.time()
ob3.foodquality()
