import time

from plyer import notification

while True:
    print("Reminder: Take a break and have Kitkat!")
    notification.notify(title="Take a break",
                        message="It's time to take a break and enjoy a Kitkat!",)
    
    time.sleep(60*60)
    #Remider every 60 minutes