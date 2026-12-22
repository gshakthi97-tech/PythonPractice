from abc import ABC, abstractmethod

class FeaturePlan(ABC):
    @abstractmethod
    def login(self):
        pass
    
    @abstractmethod
    def logout(self):
        pass

    def verifyIfAbstract():
        pass

class WebApp(FeaturePlan):
    def login(self):
        print("Logged in successfully")

    def logout(self):
        print("logged out successfully")


w=WebApp()
w.login()
w.logout()
