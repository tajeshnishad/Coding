from Users import User,Admin,Privileges
admin_1 = Admin('naveen','kumar','naveengalaxy2003@gmail.com',8309063571)
print(admin_1.describe_user())

print("\n")


admin_1.privilege.show_privileges('can add posts','can del posts','can ban users','can add users')
