class User:
    def __init__(self,f_name,l_name,email,ph_num):
        self.f_name = f_name
        self.l_name = l_name
        self.email = email
        self.ph_num = ph_num
        self.login_attempts = 0

    def describe_user(self):
        return (f"Full Name: {self.f_name.title()} {self.l_name.title()}\n"
                f"Email: {self.email}\n"
                f"Phone: {self.ph_num}")

    def greet_user(self):
        return (f"{self.f_name} {self.l_name}, we are happy to see you back again!")

    def increment_login_attempts(self,login = None):
        self.login_attempts = login
        if login != None:
            self.login_attempts += 1
            print(f"Login Attempts: {self.login_attempts}")

        else:
            print(f"Login Attempts: {self.login_attempts}")

    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f"Login Attempts has been reset: {self.login_attempts}")

class Privileges:
    def show_privileges(self,*privileges):
        print(f"Access only to the Admin's are:")
        for privilege in privileges:
            print(f"-{privilege}")
            
class Admin(User):
    def __init__(self,f_name,l_name,email,ph_num):
        super().__init__(f_name,l_name,email,ph_num)
        self.privilege = Privileges()


        

