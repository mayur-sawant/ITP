import os
import sys
import time

class invalid(Exception):
    pass
class receipt:
    id2="mk"
    pas2=123
    ch = 0 
    ch2 = 0
    quantity = ' '
    choice = {1:"Order items", 2:"Edit Order", 3:"Confirm Order", 4:"Exit"}
    menu = {1:"Burger", 2:"Pizza", 3:"French fries", 4:"Cold Drink",5:"Done..."}
    order_item = []
    order_amount = []
    order_quantity = []
    price = [120,250,80,60]
    pay = ' '
    
    def __init__(self,id1,pas1):
        self.id1=id1
        self.pas1=pas1

    def login(self):
        if self.id1==self.id2 and self.pas1==self.pas2:
            self.clear()
            print("------login successful--------")
            self.main_menu()
        else :
            raise invalid("------invalid login credentials------")

    def main_menu(self):
        print("---Welcome to Our Restaurant---")

        while (self.ch!=4):
            print("\n------ Select Option ------")
            for i in self.choice:
                print(i,"-",self.choice[i])
            print("-----------------")
            self.ch=int(input("Enter you choice  "))
            
            if self.ch == 1:
                self.clear()
                self.order_items()
            elif self.ch == 4:
                print("----Thank you | Visit Again----")
            elif self.ch == 2:
                self.clear()
                self.edit_order()
            elif self.ch == 3:
                self.payment()
            self.clear()
                

    def order_items(self):
        self.ch2=0
        while self.ch2!=5:
            print("\n------ MENU ------")
            print("--No.--Name--Price-")
            for i in range(1,5):
                print(i,"-",self.menu[i],"-",self.price[i-1])
            print("5 - Done...")
            print("--------------------")
            self.ch2 = int(input("Enter Item Id  "))
            if self.ch2 == 5:
                break
            self.quantity = int(input('Enter Quantity  '))
            amount = self.price[self.ch2-1] * self.quantity
                    
            self.order_item.append(self.ch2)
            self.order_quantity.append(self.quantity)
            self.order_amount.append(amount)
            print("Item added successfully")
            time.sleep(1)
            self.clear()
            #print(self.order_item,self.order_amount, self.order_quantity)
                    

    def edit_order(self):
            edit = 0
            print(' ')
            print("-----Current Order----")
            print("----Name--Qnty--Price-")
        
            while edit !=3 :
                for i in range (len(self.order_item)):
                    print(i+1, '-',self.menu[self.order_item[i]], " ",self.order_quantity[i], " ",self.order_amount[i])
                print("--------------------")
                print("1. Delete item \n2. Add more itemes \n3. Done....")
                edit = int(input("Enter your choice  "))
                if edit == 3:
                    self.clear()
                    break
                elif edit == 1:
                    num = int(input("Enter item number to remove  "))
                    del self.order_item[num-1]
                    del self.order_quantity[num-1]
                    del self.order_amount[num-1]
                    
                elif edit == 2:
                    self.order_items()
                self.clear()

    def payment(self):
            print(' ')
            print("-----Enter your Payment method----")
            self.pay = input("Enter here..  ")
            self.clear()
            self.bill()

    def bill(self):
            print(' ')
            print("--------Final Bill--------")
            for i in range (len(self.order_item)):
                print(i+1, '-',self.menu[self.order_item[i]], " ",self.order_quantity[i], " ",self.order_amount[i])
            print("--------------------------")
            print('Total            Rs',sum(self.order_amount))
            print("Payment Method -", self.pay)
            print("--Thank you | Visit again--")
            
            sys.exit()
    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        

try :
    a=input("Enter usename : ")
    b=int(input("Enter password : "))
    obj=receipt(a,b)
    obj.login()
except invalid as e:
    print(e)
