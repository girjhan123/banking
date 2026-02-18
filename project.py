import mysql.connector
import random

conn = mysql.connector.connect(
    host="localhost",
    port=3307,  # if MySQL runs on 3307
    user="root",
    password="Gidyon$2002",
    database="bank"
)

cur = conn.cursor()

'''.........................................................................................'''

def user_registration():
    name = input('\nEnter your full name : ')
    pin = int(input('set a 4-digit pin : '))

    while (1000>pin or pin>9999) :
        print('\nPlease enter valid pin of 4 digits')
        pin = int(input('set 4-digit pin : '))
    
    data = 'insert into users(full_name,pin) values(%s,%s)'

    cur.execute(data,(name,pin))
    conn.commit()

    print('\nRegistration successful!')
    print(f'Your account number is {cur.lastrowid}\n')


def user_login():
    while True : 
        acc_no = int(input('\nEnter your account number : '))
        pin = int(input('Enter your 4 digit pin : '))
        data = 'select * from users where account_no = %s and pin = %s'
        cur.execute(data,(acc_no,pin))
        details = cur.fetchone()

        if details :
            print(f'\nWelcome, {details[1]}')
            user_dashboard(acc_no)
            break
        else :
            print('\nInvalid account number or pin!')
            ac_no = input('\nForgot account number? (y/n) : ')
            if ac_no == 'y' or ac_no =='Y' :
                name = input('Enter Full name as given while registration : ')
                cur.execute('select account_no from users where full_name = %s',(name,))
                data = cur.fetchone()
                print(f'\nYour account number is : {data[0]}')
            else :
                pass

def user_dashboard(acc_no):
    while True :
        print('\n<------ User Dashboard ------>\n')
        print('1. View Account Details')
        print('2. Credit Amount')
        print('3. Debit Amount')
        print('4. Change Pin')
        print('5. View Statement')
        print('6. Delete a User Account')

        print('7. Logout')

        action = int(input('\nEnter your action(1-6) : '))

        if action == 1 :
            view_account_details(acc_no)
        elif action == 2 :
            credit_amount(acc_no)
        elif action == 3 :
            debit_amount(acc_no)
        elif action == 4 :
            change_pin(acc_no)
        elif action == 5 :
            view_statement(acc_no)
        elif action == 6 :
              delete_user_account()
        elif action ==7:
            break
        else :
            print('\nPlease enter a valid choice')

"""def view_account_details(acc_no):
    query = 'select * from users where account_no = %s'
    cur.execute(query,(acc_no,))
    data = cur.fetchone()
    print(f'\nAccount number: {data[0]} \nFull name : {data[1]} \nBalance : {data[3]:.2f}')"""
def view_account_details(acc_no):
    query = 'select * from users where account_no = %s'
    cur.execute(query, (acc_no,))
    data = cur.fetchone()

    if data is None:
        print("\n❌ Account not found!")
        return

    print(f'\nAccount number: {data[0]}')
    print(f'Full name     : {data[1]}')
    print(f'Balance       : {data[3]:.2f}')


def view_statement(acc_no):
    cur.execute('select transaction_type, amount, transaction_date from transactions where account_no = %s',(acc_no,))
    data = cur.fetchall()

    print("\n--- Statement ---")
    for i in data :
        print(f'Date : {i[2]} | Transaction : {i[0]} | Amount : {i[1]}')
        print()

def credit_amount(acc_no):
    amt = int(input('\nEnter the amount to credit : '))
    cur.execute('insert into transactions(account_no, transaction_type, amount) values (%s,%s,%s)',(acc_no,'credit',amt))
    conn.commit()
    cur.execute('update users set balance = balance + %s where account_no = %s',(amt,acc_no))
    print('\nAmount successfully credited to your account.')
    conn.commit()

def debit_amount(acc_no):
    amt = int(input('\nEnter the amount to withdraw : '))

    # Check balance
    cur.execute('select balance from users where account_no = %s', (acc_no,))
    bal = cur.fetchone()[0]

    if amt > bal:
        print("\n❌ Insufficient balance!")
        return
    
    cur.execute('insert into transactions(account_no, transaction_type, amount) values (%s,%s,%s)',
                (acc_no,'debit',amt))
    conn.commit()

    cur.execute('update users set balance = balance - %s where account_no = %s',(amt,acc_no))
    conn.commit()

    print('\nAmount successfully debited from your account.')
    
def delete_user_account():
    ac_no = int(input('\nEnter account number to delete : '))

    # Check if exists
    cur.execute('select * from users where account_no = %s', (ac_no,))
    data = cur.fetchone()

    if not data:
        print("\n❌ No user found with that account number.")
        return
    
    # Delete transactions first (foreign key rules)
    cur.execute('delete from transactions where account_no = %s', (ac_no,))
    cur.execute('delete from users where account_no = %s', (ac_no,))
    conn.commit()

    print("\n✔ Account deleted successfully!")


def change_pin(acc_no):
    while True : 
        ac_no = int(input('\nPlease enter your account number : '))
        if ac_no == acc_no :
            while True : 
                otp = random.randint(100000,999999)
                print('Your otp : ',otp)
                verify = int(input('Enter otp for pin change : '))
                if otp == verify :
                    print('OTP Verified Successfully.')
                    while True : 
                        pswd = int(input('\nEnter new 4-digit password : '))
                        if pswd>999 or pswd<10000:
                            cur.execute('update users set pin = %s where account_no = %s',(pswd,acc_no))
                            print('\nPassword changed successfully!')
                            conn.commit()
                            break
                        else :
                            print('Invalid pin!')
                    break
                else :
                    print('Invalid otp!')
            break
        else :
            print('Please provide correct account number.')
'''.......................................................................................................................'''

def admin_login():
    while True : 
        user = input('\nEnter username : ')
        pswd = input('Enter password : ')

        cur.execute('select * from admin')
        data = cur.fetchone()

        if user == data[0] and pswd == data[1] :
            print('\nHello, Admin!')
            admin_dashboard()
            break
        else :
            print('\nInvalid credentials')

def admin_dashboard():
    while True :
        print('\n<-------------Admin Dashboard------------>')
        print('\n1. View all users')
        print('2. View details of a user')
        print('3. View Transactions of a user')
        print('4. View Transactions of a day')
        print('5. Logout')

        ch = int(input('\nEnter your choice(1-5) : '))

        if ch == 1 :
            view_all()
        elif ch == 2 :
            view_user_details()
        elif ch == 3 :
            view_user_transactions()
        elif ch == 4 :
            view_day_transactions()
        elif ch == 5 :
            break
        else :
            print('\nPlease choose valid input')

def view_all():
    cur.execute('select account_no, full_name from users')
    data = cur.fetchall()

    for i in data :
        print(f'Ac_no : {i[0]} Name : {i[1]}')

def view_user_details():
    ac_no = int(input('\nEnter account number of the user : '))
    cur.execute('select * from users where account_no = %s',(ac_no,))
    data = cur.fetchone()

    print(f'\nAc_no : {data[0]}')
    print(f'Full name : {data[1]}')
    print(f'Pin : {data[2]}')
    print(f'Balance : {data[3]}')

def view_user_transactions():
    ac_no = int(input('\nEnter account number of the user : '))
    cur.execute('select * from transactions where account_no = %s',(ac_no,))
    data = cur.fetchall()

    print('\nID | Ac_no | Transaction | Amount   | Date')
    for i in data :
        
        print(f'{i[0]:<3}    {i[1]:<4}  {i[2]:<10}    {i[3]:<7}   {i[4]}')

def view_day_transactions():
    date = input('\nEnter the Date(yyyy-mm-dd) :')
    cur.execute('select * from transactions where date(transaction_date) = %s',(date,))
    data = cur.fetchall()

    print('\nID | Ac_no | Transaction | Amount ')
    for i in data :
        print(f'{i[0]:<3}    {i[1]:<4}  {i[2]:<10}    {i[3]}')

        
'''.......................................................................................................................'''
        
def main():
    print(''*10,'Welcome to MAXIMUS BANK🏦',''*10)
    while True :
        print('\n1. User login')
        print('2. New User Registration')
        print('3. Admin login')
        print('4. Exit')

        ch = int(input('\nChoose your requirement(1-4) : '))
        
        if ch == 1 :
            user_login()

        elif ch == 2 :
            user_registration()

        elif ch == 3 :
            admin_login()

        elif ch == 4 :
            print('\nVisit again, Have a nice day!')
            break

        else :
            print('Please enter between 1-4 only!')

    cur.close()
    conn.close()

        
main()
