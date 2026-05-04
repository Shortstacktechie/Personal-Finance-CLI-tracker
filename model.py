from datetime import datetime
import os
import csv


base_path = os.path.dirname(__file__)
csv_file_path = os.path.join(base_path, "transaction.csv")
last_id_path = os.path.join(base_path, "last_id.txt")




class Transactions:
  def __init__(self, id, date, type, category, amount, note):
    self.id = id
    self.date = date
    self.type = type
    self.category = category
    self.amount = amount
    self.note = note
    

#gets real time dat object
def date_now():
  date_now = datetime.now()
  date_now = date_now.strftime("%Y-%m-%d")
  return date_now

#also for auto counting id, write a function that checks if transaction list is empty and if last.id.txt contains a value, if transaction list is empty and transaction list contains a value, then change the value in last_id.txt to null

#also for count
def get_inputCount():
  with open(csv_file_path, "r") as f:
    reader = csv.reader(f)
    rows = list(reader)
  return len(rows)

def save_lastId(last_id):
  with open(last_id_path, "w") as f:
    f.write(str(last_id))
def read_last_id():
  if not os.path.exists(last_id_path):
    return None
  with open(last_id_path, "r") as f:
    last_id = f.read()
    if last_id != "":
      return int(last_id)
    else:
      return None
def update_last_id():
 with open(last_id_path, "w") as f:
    f.write("")
def get_last_id():
  myList = from_row(load_transactions())
  if not myList:
    return "" 
  last_id = myList[-1].id
  return last_id
def save_last_id():
  last_id = get_last_id()
  save_lastId(last_id)
 
  

#checks if header exist and adds header if it doesn't
def add_header():
  header = ["ID", "Date", "Type", "Category","Amount", "Note"]

  # Handle case where file doesn't exist yet
  if not os.path.exists(csv_file_path):
      with open(csv_file_path, "w", newline="") as f:
          writer = csv.writer(f)
          writer.writerow(header)
      return  # done, no need to continue

  with open(csv_file_path, "r") as f:
      reader = csv.reader(f)
      rows = list(reader)

  if not rows or rows[0] != header:
      rows.insert(0, header)
      with open(csv_file_path, "w", newline="") as f:
          writer = csv.writer(f)
          writer.writerows(rows)


#changes object properties to a list
def to_row(transaction):
  object_list = [transaction.id, transaction.date,transaction.type,transaction.category,transaction.amount,transaction.note]
  return object_list

#
#takes object list given and adds obj_list to the csv file
def add_transaction(obj_list):
  add_header()
  with open(csv_file_path, "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(obj_list)


#used to retrieve all rows form the csv file and turns each row into a transaction object and makes the object attributes into a list

def check_transaction(transactions):
  if transactions == []:
    return "empty"
  last_id = read_last_id()
  header = ["ID", "Date", "Type", "Category","Amount", "Note"]
  if len(transactions) == 1 and last_id != None and transactions[0] == header:
    print("Previous transaction records have been deleted")
    return "deleted"
  

def transform_rows(transactions, transactions_holder):
  for row in transactions[1:]:  # skip header row with [1:]
    if not row:        # skip any empty lines
        continue
    id       = int(row[0])
    date     = datetime.strptime(row[1], "%Y-%m-%d").date()
    type_    = row[2]
    category = row[3]
    amount   = float(row[4])
    note     = row[5]
    transaction = Transactions(id, date, type_, category, amount, note)
    transactions_holder.append(transaction)
  return transactions_holder
 
   
def from_row(transactions, all_list = False):
    status = check_transaction(transactions)

    if status == "empty" or status == "deleted":
      return []
  
    if all_list == False:
      transactions_list = []
      transform_rows(transactions, transactions_list)
      return transactions_list
    else:
      transaction_list = []
      transform_rows(transactions, transaction_list)
      transactions_list_all = []
      transactions_list_all.append(transactions[0])
      for transaction in transaction_list:
        transactions_list_all.append(transaction)
      return transactions_list_all
    
def load_transactions():
  add_header()
  with open(csv_file_path, "r") as f:
    reader = csv.reader(f)
    rows = list(reader)
    return rows 

def update_file(newList):
  header = ["ID", "Date", "Type", "Category", "Amount", "Note"]
  with open(csv_file_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)  
    writer.writerows(newList)  
  #i would have done add_header() here but the method i used here is more efficient than calling add_header again


def add_command_function(date,type,category,note,amount):
  save_lastId = read_last_id()
  length = get_inputCount()
  if length ==  0:
    id = 1
  elif save_lastId != None:
    id = save_lastId + 1
    update_last_id()
  else:
    last_id = get_last_id()
    id = last_id + 1
  
  transaction = Transactions(id, date, type, category,amount, note)
  #converts each transaction object value into a  list and returns it(m.tow_row()), then m.add takes the returned list and adds it to the csv file  
  add_transaction(to_row(transaction))
  print("Transaction added successfully")

def delete_command_function(transaction_id):
  save_last_id()
  transactions_list = from_row(load_transactions())
  found = False
  for row in transactions_list:
    if row.id == transaction_id:   # assuming from_row returns Transaction objects
        transactions_list.remove(row)
        found = True
        break
    
  if not found:
      print(f"Transaction id {transaction_id} not found") 
  else:
      transactions_list = [to_row(transaction) for transaction in transactions_list]
      update_file(transactions_list)
      print(f"Transaction id {transaction_id} has been deleted")


#this part of the code handles the list functions: listing all transaction and listing by category

def list_get_transactions():
  rows = load_transactions()
  transaction_list = from_row(rows, True)
  #returns none if there are no transaction records
  if transaction_list == []:
    return []
 
  return transaction_list

def list_print_transaction(transaction):
  if transaction.type == "expense":
      print("\033[91m" + str(transaction.id).ljust(5), str(transaction.date).ljust(15), transaction.type.ljust(10), transaction.category.ljust(15), str(transaction.amount).ljust(10), transaction.note.ljust(10) + "\033[0m" )
  else:
      print("\033[92m" + str(transaction.id).ljust(5), str(transaction.date).ljust(15), transaction.type.ljust(10), transaction.category.ljust(15), str(transaction.amount).ljust(10), transaction.note.ljust(10) + "\033[0m" )


def list_command_function():
  transaction_list = list_get_transactions()
  if transaction_list == []:
    print("No transactions records yet!!!")
    return
  
  #prints header 
  print(transaction_list[0][0].ljust(5), transaction_list[0][1].ljust(15), transaction_list[0][2].ljust(10), transaction_list[0][3].ljust(15), transaction_list[0][4].ljust(10), transaction_list[0][5])
  for transaction in transaction_list[1:]:
    list_print_transaction(transaction)
  
def list_category_transaction(transaction_list, category):
  print("\033[94m" + category.rjust(50) + "\033[0m")

  #prints header
  print(transaction_list[0][0].ljust(5), transaction_list[0][1].ljust(15), transaction_list[0][2].ljust(10), transaction_list[0][3].ljust(15), transaction_list[0][4].ljust(10), transaction_list[0][5])
  for transaction in transaction_list[1:]:
    if transaction.category == category:
      list_print_transaction(transaction)


def list_by_category(category):
  transaction_list = list_get_transactions()
  if transaction_list == []:
    print("No transactions records yet!!!")
    return
  categories = []
  for transaction in transaction_list[1:]:
    if transaction.category not in categories:
      categories.append(transaction.category)
  categories = sorted(categories)

  #print transaction by categories
  if category == "all":
    for category in categories:
      list_category_transaction(transaction_list, category)
      
      
  elif category in categories:
    list_category_transaction(transaction_list, category)
  
  else:
    print(f"Category {category} not found")

def list_range_filter(from_date, to_date):
  transaction_list = list_get_transactions()
  
  range_list = []

  from_year, from_month = int(from_date[:4]), int(from_date[5:7])
  to_year, to_month = int(to_date[:4]), int(to_date[5:7])

  year, month = from_year, from_month

  while (year, month) <= (to_year, to_month):
      range_list.append(f"{year}-{month:02d}")

      # Increment month
      if month == 12:
          month = 1
          year += 1
      else:
          month += 1
  
  for month in range_list:
    print("\033[94m" + month.rjust(50) + "\033[0m")
    print(transaction_list[0][0].ljust(5), transaction_list[0][1].ljust(15), transaction_list[0][2].ljust(10), transaction_list[0][3].ljust(15), transaction_list[0][4].ljust(10), transaction_list[0][5])
    for transaction in transaction_list[1:]:
      if transaction.date.strftime("%Y-%m") == month:
        list_print_transaction(transaction)




def summary_logic(transaction_list):
  income_sum = sum([transaction.amount for transaction in transaction_list if transaction.type == "income"])
  expense_sum = sum([transaction.amount for transaction in transaction_list if transaction.type == "expense"])
  
  net = income_sum - expense_sum
   
  expense_transaction_list = [transaction for transaction in transaction_list if transaction.type == "expense"]
  categories = []
  for transaction in expense_transaction_list:
    if transaction.category not in categories:
      categories.append(transaction.category)

  category_sum_holder = {}
  for category in categories:
    category_sum = sum([transaction.amount for transaction in expense_transaction_list if transaction.category  == category])
    category_sum_holder[category] = category_sum  

  sorted_category_sum_holder = tuple(sorted(category_sum_holder.items(), key=lambda x: x[1], reverse=True))
  
  print(f"{'Total Income:':<20} ₦ {income_sum:>12,.2f}")
  print(f"{'Total Expense:':<20} ₦ {expense_sum:>12,.2f}")
  print(f"{'Net:':<20} ₦ {net:>12,.2f}")
  print("")
  print("")
  print("\033[93m" + "Top Expense".ljust(40) + "\033[0m")
  for sorted_sum in sorted_category_sum_holder:
      percentage = (sorted_sum[1] / expense_sum * 100) if expense_sum > 0 else 0
      print(f"  {sorted_sum[0]:<15} ₦ {sorted_sum[1]:>12,.2f}  ({percentage:.1f}%)")

    
def summary_command_function():
  transaction_list = list_get_transactions()
  if transaction_list == []:
    print("No transactions records yet!!!")
    return
  summary_logic(transaction_list[1:])
 
def summary_month_filter(month):
  transaction_list = list_get_transactions()
  if transaction_list == []:
    print("No transactions records yet!!!")
    return
  
  month_transaction_list = []
  for transaction in transaction_list[1:]:
    transaction.date = str(transaction.date)
    if transaction.date[0:7] == month:
      month_transaction_list.append(transaction)

  if month_transaction_list == []:
    print(f"No transaction found for {month}")
  else:
    summary_logic(month_transaction_list)



  
