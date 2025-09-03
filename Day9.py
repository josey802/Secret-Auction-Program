import art
import os

def clear():
   os.system('cls' if os.name == 'nt' else 'clear')

def run_auction(winners):
    # Run an auction only for the given players. Used for ties specifically.
    new_bids = {}
    for name in winners:
        while True:
            try:
                bid = int(input(f"{name.title()}, enter your tie-break bid:\n$"))
                new_bids[name] = bid
                clear()
                break
            except ValueError:
                print("Invalid input, enter a number.")
    return new_bids

bid_database = {}
while True:
  print(art.logo)
  name = input("What is your name? \n").lower()
  while name in bid_database:
    print("That name is already taken. Please use a different one.")
    name = input("Enter a unique name: ").lower()

  while True:
    try:
      bid = int(input("What is your bid?\n$"))
      break
    except ValueError:
      print('You typed in the wrong input, Try again')
      continue  

  bid_database[name] = bid
  while True:
    other_bidders = input("Are there any other bidders ?(Yes/No) \n").lower()
    if other_bidders not in ('yes', 'no'):
      print("You typed in the wrong input, Try again")
      continue
    else:
      break
  if other_bidders == 'yes':
     clear()
     continue
    
  elif other_bidders == "no":
    clear()
    break

highest_bid = max(bid_database.values())
winners = [name for name, bid in bid_database.items() if bid == highest_bid] 

while len(winners) > 1:
  print(f"It's a tie! {','.join(winners).title()} all bid ${highest_bid}.")
  print("Starting a tie-break auction...")
  bid_database = run_auction(winners)
  highest_bid = max(bid_database.values())
  winners = [name for name, bid in bid_database.items() if bid == highest_bid]

print(art.winner)

print(f"The highest bid is ${highest_bid}, {winners[0].title()} is the winner!")
