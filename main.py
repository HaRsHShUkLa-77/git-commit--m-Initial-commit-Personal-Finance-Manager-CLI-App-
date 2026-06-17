from pathlib import Path
import json
from datetime import datetime
from abc import ABC, abstractmethod

database= 'FinanceMangaer.json'

data = {
    'income': [],
    'expense': [],
    'budget': 0
}

if Path(database).exists():
    with open (database, 'r') as f:
        data = json.load(f)

def save():
    with open (database, 'w') as f:
        json.dump(data, f, indent=4)



class FinanceManager(ABC):
    
    @abstractmethod
    def setid(self):
        pass

    # @abstractmethod
    # def add(self):
    #     pass

    # @abstractmethod
    # def view(self):
    #     pass

    # @abstractmethod
    # def search(self):
    #     pass

    # @abstractmethod
    # def delete(self):
    #     pass

    
class income(FinanceManager):

    def setid(self):
        if len(data['income'])==0:
            return 1
        
        id = 0
        for i in data['income']:
            if i['id']>id:
                id = i['id']
        return id+1
    
    def addincome(self):
        date = datetime.now().strftime('%Y-%m-%d')
        time = datetime.now().strftime('%H:%M:%S')
        id = self.setid()
        amount = float(input('enter Amount: '))
        source = input('Enter source: ')


        data['income'].append({
            'date': date,
            'time': time,
            'id' : id,
            'amount': amount,
            'source' : source

        })
        save()
        print('income added Sucessfully')

    def viewallincome(self):
        if len(data['income'])==0:
            print('no transaction yet')
            return
        total=0
        for i in data['income']:
            total+=1
            print(f'----- Transaction {total} -----')
            for key, value in i.items():
                print(f'{key} : {value}')
            print()

    def searchincome(self):
        if len(data['income'])==0:
            print('no transaction yet')
            return
        
        try:
            id = int(input('enter id of the transaction you want to search: '))
        except ValueError:
            print('enter a valid number')
            return
        
        for i in data['income']:
            if i['id']==id:
                for key, value in i.items():
                    print(f'{key} : {value}')
                return
        print('no transaction found with this id')

    def deleteincome(self):
        if len(data['income'])==0:
            print('no transaction yet')
            return
        
        try:
            id = int(input('enter id of the transaction you want to search: '))
        except ValueError:
            print('enter a valid number')
            return
        
        for i in data['income']:
            if i['id']==id:
                data['income'].remove(i)
                save()
                print('transaction deleted')
                return
        print('no transaction found with this id')

    def totalincome(self):
        if len(data['income'])==0:
            print('no transaction yet')
            return
        
        total=0
        for i in data['income']:
            total+=i['amount']
        print(f'TOTAL INCOME IS {total}')

    def monthlyincomesummary(self):
        if len(data['income'])==0:
            print('no income found ')
            return
        
        total=0
        for j in data['income']:
            total+=j['amount']

        d={}
        for i in data['income']:
            if i['source'] in d:
                d[i['source']]+= i['amount']
            else:
                d[i['source']]=i['amount']
        
        print(f'----- Total Income -----')
        print(f'Total Income = {total}')
        for key, value in d.items():
            print(f'{key} : {value}')
        print()
            
        


class expense(FinanceManager):
    def setid(self):
        if len(data['expense'])==0:
            return 1
        
        id = 0
        for i in data['expense']:
            if i['id']>id:
                id = i['id']
        return id+1
    
    def addexpense(self):
        date = datetime.now().strftime('%Y-%m-%d')
        time = datetime.now().strftime('%H:%M:%S')
        id = self.setid()
        category = input('Enter Category: ')
        amount = float(input('enter Amount: '))
        

        
        data['expense'].append({
            'date': date,
            'time': time,
            'id' : id,
            'amount': amount,
            'category' : category

        })
        save()
        
        print('expense added Sucessfully')

    def viewallexpense(self):
        if len(data['expense'])==0:
            print('no transaction yet')
            return
        total=0
        for i in data['expense']:
            total+=1
            print(f'----- Transaction {total} -----')
            for key, value in i.items():
                print(f'{key} : {value}')
            print()

    def searchexpense(self):
        if len(data['expense'])==0:
            print('no transaction yet')
            return
        
        try:
            id = int(input('enter id of the transaction you want to search: '))
        except ValueError:
            print('enter a valid number')
            return
        
        for i in data['expense']:
            if i['id']==id:
                for key, value in i.items():
                    print(f'{key} : {value}')
                return
        print('no transaction found with this id')

    def deleteexpense(self):
        if len(data['expense'])==0:
            print('no transaction yet')
            return
        
        try:
            id = int(input('enter id of the transaction you want to search: '))
        except ValueError:
            print('enter a valid number')
            return
        
        for i in data['expense']:
            if i['id']==id:
                data['expense'].remove(i)
                save()
                print('transaction deleted')
                return
        print('no transaction found with this id')

    def totalexpense(self):
        if len(data['expense'])==0:
            print('no transaction yet')
            return
        
        total=0
    
        for i in data['expense']:
            total+=i['amount']

        print(f'TOTAL expense IS {total}')

    def monthlyexpensesummary(self):
        if len(data['expense'])==0:
            print('no expense found')
            return
        
        total=0
        d={}
        for i in data['expense']:
            total+=i['amount']
            if i['category'] in d:
                d[i['category']]+= i['amount']
            else:
                d[i['category']]= i['amount']

        print('----- Total Expense -----')
        print(f'Total expense  {total} ')


        for key, value in d.items():
            print (f'{key} : {value}')
        print()
        
        
class budget:
    
    def setupdate(self):
        b=int(input('set your budget: '))
        data['budget']= b
        save()
        print(f'your bugget is {b} ')

    def viewbudget(self):
        print(f'Current Budget: ₹{data["budget"]}')

    def totale(self):
        total2 =0
        for i in data['expense']:
            total2 += i['amount']
        
        return total2
    
    def budgetstatus(self):
        remaining = data['budget'] - self.totale()

        if remaining >= 0:
            print(f'Your budget left is ₹{remaining}')
        else:
            print(f'You exceeded your budget by ₹{abs(remaining)}')
            

i=income()
e=expense()
bu=budget()
        
a = input('please enter your name: ')
print(f'Welcomr {a} to your personal Finance Manager')
print()

while True:
    print('enter 1 to operate income transactions')
    print('enter 2 to operate expense transactions')
    print('enter 3 to operate Budget')
    print('enter 4 to end programme')
    try:    
        b= int(input('enter your choice'))
    except ValueError:
        print('choose between 1, 2 and 3')
        continue

    if b==1:
        while True:
            print('press 1 to add income')
            print('press 2 to view all income')
            print('press 3 to search income through id')
            print('press 4 to delete income')
            print('press 5 to check total income')
            print('press 6 to  to check monthly income summary')
            print('press 7 to go back to main menu')
        
            try:
                choice = int(input('enter your choice: '))
                
            except ValueError:
                print('choose between the above option')
                continue

            if choice ==1:
                i.addincome()

            elif choice ==2:
                i.viewallincome()

            elif choice==3:
                i.searchincome()

            elif choice==4:
                i.deleteincome()
            
            elif choice==5:
                i.totalincome()
            
            elif choice==6:
                i.monthlyincomesummary()

            elif choice == 7:
                print ('----- MAIN MENU -----')
                break
            
            else:
                print('invalid choice')
            

    elif b==2:
        while True:
            print('press 1 to add expense')
            print('press 2 to view all expense')
            print('press 3 to search expense through id')
            print('press 4 to delete expense')
            print('press 5 to check total expense')
            print('press 6 to  to check monthly expense summary')
            print('press 7 to go back to main menu')
        
            try:
                choice1 = int(input('enter your choice: '))
                
            except ValueError:
                print('choose between the above option')
                continue

            if choice1 == 7:
                print ('----- MAIN MENU -----')
                break

            elif choice1 ==1:
                e.addexpense()

            elif choice1 ==2:
                e.viewallexpense()

            elif choice1==3:
                e.searchexpense()

            elif choice1==4:
                e.deleteexpense()
            
            elif choice1==5:
                e.totalexpense()
            
            elif choice1==6:
                e.monthlyexpensesummary()
            

            
            else:
                print('invalid choice')
            

    elif b==3:
        while True:
            print('press 1 to set or update budget')
            print('press 2 to view budget')
            print('press 3 to check budget status')
            print('press 4 to go back to main menu')
        
            try:
                choice2 = int(input('enter your choice: '))
                
            except ValueError:
                print('choose between the above option')
                continue

            if choice2 ==1:
                bu.setupdate()

            elif choice2==2:
                bu.viewbudget()
            
            elif choice2==3:
                bu.budgetstatus()

            elif choice2 == 4:
                print ('----- MAIN MENU -----')
                break

            else:
                print('invalid choice')

    elif b==4:
        print('thankyou visit again')
        break

    





    