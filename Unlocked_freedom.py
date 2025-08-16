import hashlib
from datetime import datetime


class Find_justice:

    def __init__(self, is_login, name, type, location):
        self.is_login = is_login
        self._name = name
        self.type = type
        self.location = location

    def login_pass(self):
        if not self.is_login:
            enter_type = input("Enter client/lawyer: ").strip().lower()
            enter_pass = input("Enter password: ").strip()

            hash_pass_lawyer = hashlib.sha256("1234lawyer".encode()).hexdigest()
            hash_pass_client = hashlib.sha256("client001".encode()).hexdigest()

            right_passkey = hashlib.sha256(enter_pass.encode()).hexdigest()
            
            if enter_type == "lawyer" and right_passkey == hash_pass_lawyer:
                print("Login successful")
                self.is_login = True
            elif enter_type == "client" and right_passkey == hash_pass_client:
                print("Login successful")
                self.is_login = True
            else:
                print("Invalid credentials")
        else:
            print("User already logged in")


class Lawyer(Find_justice):
    lawyer_list = [] 

    def __init__(self, is_login, name, type, location, field):
        super().__init__(is_login, name, type, location)
        self.field = field
        self.requests = []  
        Lawyer.lawyer_list.append(self) 

    @classmethod
    def lawyer_session(cls, field):
        
        search = []
        for lawyer in cls.lawyer_list:
            if field.lower() == lawyer.field.lower():
                search.append(lawyer)
        return search

    def accept_client_request(self):
        
        if not self.requests:
            print(f"{self._name} has no client requests.")
            return

        print(f"\n{self._name}, you have client requests:")
        for i, client in enumerate(self.requests, start=1):
            print(f"{i}. {client._name} from {client.location}")

        choice = int(input("Enter number of client to accept: "))
        if 1 <= choice <= len(self.requests):
            accepted_client = self.requests.pop(choice - 1)
            print(f"{self._name} accepted request from {accepted_client._name}.")
        else:
            print("Invalid choice.")
    @property
    def name(self):
        if self.is_login==True:
            acess_time=datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            print(f"{self._name} was accessed at {acess_time}")
            return self._name
        else:
            return("not logged in")
    @name.setter
    def name(self,new_name):
        if isinstance(new_name,str):
           self._name=new_name

        else:
            return("new name must be a string")

class Client(Find_justice):
    def __init__(self, is_login, name, type, location):
        super().__init__(is_login, name, type, location)

    def get_lawyer_request(self, field):
        
        result = Lawyer.lawyer_session(field)
        if not result:
            print("No lawyer found in this field.")
            return
        
        print("\nAvailable Lawyers:")
        for i, lawyer in enumerate(result, start=1):
            print(f"{i}. {lawyer.name} - {lawyer.field} in {lawyer.location}")
        
        choice = int(input("Choose a lawyer to send request (number): "))
        if 1 <= choice <= len(result):
            chosen_lawyer = result[choice - 1]
            chosen_lawyer.requests.append(self)
            print(f"Request sent to {chosen_lawyer.name}.")
        else:
            print("Invalid choice.")





lawyer1 = Lawyer(True, "John", "lawyer", "Nairobi", "Criminal Law")
lawyer2 = Lawyer(True, "Jane", "lawyer", "Meru", "Family Law")
lawyer3 = Lawyer(True, "Bob", "lawyer", "Mombasa", "Corporate Law")
lawyer1.name="Eve"


lawyer1.login_pass()


client1 = Client(True, "Alice", "client", "Nairobi")




client1.login_pass()



client1.get_lawyer_request("Family Law")



lawyer2.accept_client_request()
