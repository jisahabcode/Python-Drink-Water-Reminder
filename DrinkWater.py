import time
from plyer import notification
while True:
    print("Please sip some water!")
    notification.notify(title="Please Drink Some Water",
                        message= "You Need To Drink Some Water",)
    time.sleep(3)