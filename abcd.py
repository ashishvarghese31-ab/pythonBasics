
class notification:
    def __init__(self,recipient,message):
        self.recipient=recipient
        self.message=message

    def send_notification(self):
        raise NotImplementedError("error")

class EmailNotification(notification):
    def send_notification(self):
        print("sending email")
        print("“To:“",self.recipient)
        print("Message:",self.message)
        print("email sented successfully")

class SMSNotification(notification):
    def send_notification(self):
        print("“sending sms”")
        print("“Mobile Number:“",self.recipient)
        print("“Message:“",self.message)
        print("“sms sented successfully”")


email=EmailNotification("abc@gmail.com","How are you")

sms=SMSNotification("9876543210","Hi hello")

notificationss = [email,sms]

for i in notificationss:
    i.send_notification()