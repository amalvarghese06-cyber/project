class Restaurant:
    def __init__(self):
        self.table={1:"Available",2:"Available",3:"Available",4:"Available",5:"Available"}
        self.drinks={"fresh lime":40,"orange juice":60,"apple juice":60,"grape":60,"chocolate":70,"vanila":70,"butterscotch":80,"briyani":140,"keema rice":120,"lollipop chicken":100,"porotta":10,"chicken curry":100,}
        self.cart={}

    def show(self):
        print("Table Seat")  
        for i in self.table:
            print(f"Table{i} : {self.table[i]}")


    def show_drinks(self):
       print("Drinks and ")
       for i in self.drinks:
          print(f"{i} : {self.drinks[i]}")

    def show_cart(self):
       print("Your Order")
       for i in self.cart:
          print(f"{i} : {self.cart[i]}")



    def book(self):
        self.show()
        try:
          name=input("Enter the name:")
          num=int(input("Enter the table number:"))
          choice=True
          while(choice):
            for i in self.table:
                if name in self.table[i]:
                  print(f" {name} already exist ,Please give another name  ")
                  name=input("Enter the name:")
                  num=int(input("Enter the table number:"))
                else:
                  choice=False
       

          if self.table[num] =="Available":
               
               self.table[num]=f"Reserved for {name}"
               print(f"Table {num} reversed for {name}")
               self.show()
          else:
               print(f"Table {num} is already reversed")
        except ValueError:
            print("Please enter correct table number:")
        except KeyError:
            print("please enter the valid table number")

    def cancel(self):
     self.show()
     try:
      name=input("Enter the name:")
      num=int(input("Enter the table number:"))
      if self.table[num]==f"Reserved for {name}" and self.table[num]:
         self.table[num]="Available"
         print("your reverseation is caneled")
         self.show()
      else:
         print(f"There is no reservation in this name")
     except ValueError:
        print("Please enter valid table number")


  
      
    def delivery(self):
       self.show_drinks()
       global total
       total=0
       choice=True
       while(choice):
         item=input("Enter your order:")
         if item in self.drinks:
            quantity=int(input("Enter the quantitiy:"))
            self.cart[item]=quantity
         else:
            print("Your order is not in the list")
            return self.delivery()
         user=input("Do you need to continue y/n:")
         if user=="n":
            choice=False
         for i in self.cart:
            a=self.drinks[i]*self.cart[i]
            total+=a
       self.bill()



          
        
    def bill(self):
       print("Resturant")
       self.show_cart()
       
       print(f"Total={total}")

     

       



    def start(self):
       print("RESTURANT")
       print("1.DELIVERY")
       print("2.SEAT BOOKING")
       try:
         choice=int(input("Enter the choice (1/2):"))
         if choice==1:
            self.delivery()
         elif choice==2:
            self.table_start()
         else:
            print("Please enter the correct choice")
            return self.start()
       except ValueError:
          print("Please enter the correct choice")
          return self.start()
      
          

    def table_start(self):
       print("1.SEAT AVAILABLE")
       print("2.BOOKING")
       print("3.BOOKING CANCEL")
       print("4.EXIT")
       choice=True
       while(choice):
          a=int(input("Enter the choice(1/4):"))
          if a==1:
             self.show()
          elif a==2:
             self.book()
          elif a==3:
             self.cancel()
          elif a==4:
             print("THANK YOU")
             choice=False




      

        
    
            
        
a=Restaurant()
a.start()



    