from Users import User
class Privileges:
    def show_privileges(self,*privileges):
        print(f"Access only to the Admin's are:")
        for privilege in privileges:
            print(f"-{privilege}")
            
class Admin(User):
    def __init__(self,f_name,l_name,email,ph_num):
        super().__init__(f_name,l_name,email,ph_num)
        self.privilege = Privileges()

admin_1 = Admin('anshul','dalal','anshuldalal02@gmail.com',2334556674)
print(admin_1.describe_user())
print("\n")
admin_1.privilege.show_privileges('can add user','can del user','can add jobs','can add employee')