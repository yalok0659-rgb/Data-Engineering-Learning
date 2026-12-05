
from random import randint
class Train:

    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self,frm,to):
        print(f"Ticket is booked in Train no: {self.trainNo} from {frm} to {to}")
    
    def getStatus(self,frm,to):
        print(f"Train no:{self.trainNo} from {frm} to {to} is running on time")

    def getFare(self,frm,to):
       print(f"Ticket fare in train no: {self.trainNo} from {frm} to {to} is {randint(200,5000)}")

status = Train(14115)
status.book("Indore","Praygraj")
status.getStatus("Indore","Praygraj")
status.getFare("Indore","Praygraj")