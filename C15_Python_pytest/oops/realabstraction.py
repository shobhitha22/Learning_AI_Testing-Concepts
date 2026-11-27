from abc import ABC, abstractmethod

class browserManager(ABC):
    def __init__(self):
        print("constrauctor")
    
    def start(self):
        pass
    
    def stop(self):
        print("stop command")
    

class ChromeBrowser(browserManager):
    def start(self):
        print("starting browser chrome")
    
tc = ChromeBrowser()
tc.start()
tc.stop()
