# #Mapping the data 
# class Instagram:
#     _password= "Nixs12345" #private
#     _followers=500

# def change_Password(self, old, new):
#     if old == self.__password:
#         self.__password=new
#         print("password changed successfully")
#     else:
#         print("Wrong password")

# def add_followers(self):
#     self.__followers +=1
#     print(f"New follower ! Total : {self.__follower}")
# def get_follower(self):
#     print(f"followers: {self.__followers}")

# #object 
# acc=Instagram()
# acc.change_password("nixs@123","newpass@456")
# acc.add_followers()
# acc.get_followers()


# #direct access nhi milega
# print(acc.__password) #error!
# print(acc.__followers) #error!

class Mobile:
    __battery=100
    def check_battery(self):
        print(self.__battery)
m=Mobile()
m.check_battery()

