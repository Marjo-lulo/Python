import threading
import time

def walk(fi):
    time.sleep(8)
    print(f"You finish walking  {fi}")
def take():
    time.sleep(2)
    print("You take out the trash")
def ma():
    time.sleep(4)
    print("You get the mail")

c = threading.Thread(target=walk,args=("Reks",))
c.start()
c1 = threading.Thread(target=take)
c1.start()
c2 = threading.Thread(target=ma)
c2.start()

c.join()
c1.join()
c2.join()

print("All chores are complete!")