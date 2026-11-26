import mysql.connector

class bank_management:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(
                user="root",password="leviackerman",host="localhost",database="bank_management"
            )
            print(self.con)
        except:
            print("Operation failed")
    def create(self,name,account,ph,bal):
       try:
           cursor = self.con.cursor()
           query = "insert into accounts(customer_name,account_type,phone,balance) values (%s,%s,%s,%s)"
           data=(name,account,ph,bal)
           cursor.execute(query,data)
           self.con.commit()
           print("Records inserted")
       except:
         print("failed")

    def read(self):
        try:
            cursor=self.con.cursor()
            query="select * from accounts order by balance desc"
            cursor.execute(query,)
            records=cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("no records found")
        except:
            print("Failed to read")

    def retrieve(self):
            try:
                cursor = self.con.cursor()
                print("1. Search by Account ID")
                print("2. Search by Customer Name")

                ch = int(input("Enter your choice:"))

                if ch==1:
                    id = int(input("Enter account id:"))
                    query = "select * from accounts where account_id=%s"
                    data = (id,)

                elif ch==2:
                    name = input("Enter customer name:")
                    query = "select * from accounts where customer_name like %s"
                    data = (name,)
                else:
                    print("Invalid choice")
                    return
                cursor.execute(query, data)
                records = cursor.fetchall()
                if records:
                    for row in records:
                        print(row)
                else:
                    print("No records found")
            except:
                print("Failed")
    def deposit(self, id):
        try:
            amount = int(input("Enter the amount to deposit:"))

            if amount <= 0:
                print("Enter a valid amount")
            else:
                cursor = self.con.cursor()
                query = "update accounts set balance=balance+%s where account_id=%s"
                data = (amount, id)
                cursor.execute(query, data)
                self.con.commit()

                if cursor.rowcount > 0:
                    print("Amount deposited successfully")
                else:
                    print("No account found")

        except:
            print("Failed to deposit")

    def withdraw(self, id):
        try:
            amount = int(input("Enter the amount to withdraw:"))

            if amount <= 0:
                print("Enter a valid amount")
            else:
                cursor = self.con.cursor()
                query = "update accounts set balance=balance-%s where account_id=%s and balance>=%s"
                data = (amount, id, amount)
                cursor.execute(query, data)
                self.con.commit()

                if cursor.rowcount > 0:
                    print("Amount withdrawn successfully")
                else:
                    print("Insufficient balance or account not found")

        except:
            print("Failed to withdraw")


    def delete(self,id):
        try:
            cursor = self.con.cursor()
            query = "delete from  accounts where account_id =%s"
            data = (id,)
            cursor.execute(query, data)
            self.con.commit()
            if cursor.rowcount > 0:
                print("Deleted sucessfully")
            else:
                print("No records")

        except:
            print("Failed")

    def summary(self):
        try:
            cursor = self.con.cursor()

            query = "select count(*) as total_acc, sum(balance) as Combined_bal, avg(balance) as Avg_bal from accounts"
            cursor.execute(query)
            records = cursor.fetchone()
            if records:
                for row in records:
                    print(row)
            else:
                print("failed")
            query = "select account_type, count(*) from accounts group by account_type"
            cursor.execute(query)
            records = cursor.fetchall()
            print("Account types")
            if records:
                for row in records:
                    print(row)
        except:
            print("failed to retrieve")

b=bank_management()

while 1:
    print("BANK MANAGEMENT SYSTEM")
    print("1. Create Account")
    print("2. View All Accounts")
    print("3. Search Account")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Delete Account")
    print("7. Account Summary")
    print("8. Exit")

    ch = int(input("Enter your choice: "))

    if ch==1:
        name = input("Enter the Customer name:")
        account= input("Enter account type(savings/Current):")
        ph = input("Enter Phone number:")
        bal=int(input("Enter the balance"))
        b.create(name,account,ph,bal)
    elif ch==2:
        b.read()
    elif ch==3:
        b.retrieve()
    elif ch==4:
        id=int(input("Enter account id:"))
        b.deposit(id)
    elif ch==5:
        id = int(input("Enter account id:"))
        b.withdraw(id)
    elif ch==6:
        id = int(input("Enter account id:"))
        b.delete(id)
    elif ch==7:
        b.summary()
    elif ch==8:
        print("Thank you")
        exit()

    else:
        print("Invalid choice")