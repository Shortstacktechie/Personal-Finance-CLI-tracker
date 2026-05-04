import model as m
import argparse
import sys


def handle_add(args):
  if args.amount <= 0:
    raise ValueError("Amount must be a positive number.")
  if ' ' in args.category:
        raise ValueError("Category must be a single word or enclosed in quotes.")
  if ' ' in args.note:
        raise ValueError("Note must be a single word or enclosed in quotes.")
  

  date = m.date_now() 
  transaction_type = args.type
  category = args.category
  amount = args.amount
  note = args.note
  m.add_command_function(date,transaction_type,category,note,amount)

def handle_delete(args):
  m.save_last_id()
  transaction_id = args.id
  m.delete_command_function(transaction_id)

def handle_list(args):
  if args.category is None and args.from_date is None and args.to_date is None:
    m.list_command_function()
  elif args.category and args.from_date is None and args.to_date is None:
    category = args.category.lower()
    m.list_by_category(category)
  elif (args.from_date and args.category is None and args.to_date is None) or (args.to_date and args.category is None and args.from_date is None):
     if args.from_date:
       print(f"Only the from date {args.from_date} filter was provided!.Both the from_date argument and to_date argument are needed ")
     elif args.to_date:
        print(f"Only the to date {args.to_date} filter was provided!.Both the to_date argument and to_date argument are needed ") 
  elif args.to_date and  args.from_date and args.category is None:
     from_date = args.from_date
     to_date = args.to_date
     m.list_range_filter(from_date, to_date)
  else:
     category = args.category.lower()
     m.list_by_category(category)
     from_date = args.from_date
     to_date = args.to_date
     m.list_range_filter(from_date, to_date)
     

def handle_summary(args):
  if args.month is None:
      m.summary_command_function()
  else:
    month = args.month
    m.summary_month_filter(month)




#
#things to use try catch for:
#use try catch to catch invalid input type(float, sting, etc)
#use try catch to catch negative value for amount 
#use try catch to catch invalid type for --type (not expense or income)
#use try catch to catch missing required arguments (like --type, --category, --amount, --note)
#use try catch to catch invalid command (not add)
#use try catch ti catch more that one word string not inside quotes for --category and --note


def main():
  parser = argparse.ArgumentParser()

  subparser = parser.add_subparsers(dest='command')
  subparser.required = True

  add_parser = subparser.add_parser('add')
  add_parser.add_argument("--type", type=str, help="enter the type of input", choices=["expense", "income"], required=True) 
  add_parser.add_argument("--category", type=str, required=True, help="Enter category of input")
  add_parser.add_argument("--amount", type=float, required=True, help="enter amount of input")
  add_parser.add_argument("--note", type=str, help="short note", required=True) 
  add_parser.set_defaults(func=handle_add)

  delete_parser = subparser.add_parser('delete')
  delete_parser.add_argument("--id", type=int, required=True,help="id of transaction to delete")
  delete_parser.set_defaults(func=handle_delete)

  list_parser = subparser.add_parser('list')
  list_parser.add_argument("--category", type=str, help="Filter transactions by category")
  list_parser.add_argument("--from_date",type=str, help="filter transaction from?")
  list_parser.add_argument("--to_date",type=str, help="filter transaction from?")
  list_parser.set_defaults(func=handle_list)

  summary_parser = subparser.add_parser('summary')
  summary_parser.add_argument("--month",type=str, help="insert the year and month to get summary of the expense for that month")
  summary_parser.set_defaults(func=handle_summary)
  

  try:
    args = parser.parse_args()
  except SystemExit:
    sys.exit(1) 

  try:
    args.func(args)
  except ValueError as e:
    print(f"Invalid input: {e}")
    sys.exit(1)
  except Exception as e:
    print(f"An unexpected error occurred: {e}")
    sys.exit(1)


 


  

main()