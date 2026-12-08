import threading
import time

resource_1 = threading.lock()
resource_2 = threading.lock()

def thread_1():
    with resource_1:
         print ("thread 1 acquire res 1")
         time.sleep(1)
         print ("thread 1 waiting for res 2")
         with resource_2:
             print ("thread 1 acquire res 2 compelete")


def thread_2():
    with resource_2:
         print ("thread 2 acquire res 2")
         time.sleep(1)
         print ("thread 2 waiting for res 1")
         with resource_1:
              print ("thread 2 acquire res 1 complete")

a = threading.Thread(target=thread_1)
b = threading.Thread(target=thread_2)

a.start()
b.start()
