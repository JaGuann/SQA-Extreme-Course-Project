import os
from Account import Account
class Backend:
    def __init__(
              self,
              account_files = "",
              available_games_files = "",
              games_collection_file = "",
              merged_transactions_files = "merged_transactions.txt",
              daily_files=None,
              user_accounts=None,
              available_games=None,
              games_collection=None           
              ):

        self._account_files = account_files
        self._available_games_files = available_games_files
        self._games_collection_file = games_collection_file 
        self._merged_transactions_file = merged_transactions_files 
        self._daily_files = daily_files if daily_files is not None else[]
        
        self._user_accounts = user_accounts if user_accounts is not None else[]
        self._available_games = available_games if available_games is not None else[]
        self._games_collection = games_collection if games_collection is not None else[]
     #    self._data_dir = "Backend/Test/data"



    # Merge daily transaction files into merged_transaction.txt
    def merge_daily_transactions(self, daily_files=None, merged_file=None):
        files_to_merge = daily_files if daily_files is not None else self._daily_files
        merged_target = merged_file if merged_file is not None else self._merged_transactions_file

        try:
             with open(merged_target, "w") as out_f:
                  for filepath in files_to_merge:
                            if not os.path.exists(filepath):
                                 print(f"ERROR: Daily Transaction file not found: {filepath}")
                                 continue
                            with open(filepath, "r") as in_f:
                                 for line in in_f:
                                      clean_line = line.rstrip("\n")
                                      # Individual END markers skipped until all files are merged
                                      if (clean_line.startswith("00") 
                                          or clean_line.startswith("END") 
                                          or not clean_line.strip()
                                          ):
                                           continue
                                      out_f.write(clean_line + "\n")

                        # Write final end-of-session transaction line
                  out_f.write(f"{'00':<31}\n")
                  return True
        except Exception as e:
                print(f"ERROR! Failed to merge daily transactions: {e}")
                return False


    # Reads current_accounts.txt availablegames.txt and gamecollection into memory lists
    def read_old_files(self):
        self._user_accounts.clear()
        self._available_games.clear()
        self._games_collection.clear()
                # fileCA = "FrontEnd B/FrontEnd B/app/currentaccounts.txt"
        try: # opens the file and reads it this for currentaccounts.txt
            with open(self._account_files, "r") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if line.startswith("END") or not line.strip():
                        break
                    username = line[0:15].strip()
                    acc_type = line[16:18].strip()
                    credit = float(line[19:28].strip())
                    # Pass in type username and credit to match Account.__init__
                    self._user_accounts.append(Account(acc_type, username, credit))

            # availablegames.txt
            with open(self._available_games_files, "r") as f:
               for line in f:
                    line = line.rstrip("\n")
                    if line.startswith("END") or not line.strip():
                         break
                    self._available_games.append(line)

            # gamescollection.txt
            with open(self._games_collection_file, "r") as f:
               for line in f:
                    line = line.rstrip("\n")
                    if line.startswith("END") or not line.strip():
                         break
                    self._games_collection.append(line)
                
            return True
        except Exception as e:
            print(f"ERROR! Fatal error reading : {e}")
            return False

    # Helper method to find account object in txt file by username
    def _find_account(self, username):
        for acc in self._user_accounts:
              if acc._username == username:
                   return acc
        return None

    # Applies all transactions from merged_transactions.txt to in-memory lines
    def apply_transactions(self):
          try:
             with open(self._merged_transactions_file, "r") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if not line.strip():
                         continue
                    code = line[0:2]

                    # End of session - 00
                    if code == "00":
                         break

                    # Transaction will reject if it would cause negative balance
                    if self.check_negative_balances(line):
                         continue

                    # Create - 01
                    if code == "01":
                         username = line[3:18].strip()
                         acc_type = line[19:21].strip()
                         credit = float(line[22:31].strip())
                         if self.check_unique_usernames(username):
                              self._user_accounts.append(Account(acc_type, username, credit))

                    # Delete - 02
                    elif code == "02":
                         username = line[3:18].strip()
                         acc = self._find_account(username)
                         if acc:
                              self._user_accounts.remove(acc)
                              self._available_games = [
                                   g for g in self._available_games
                                   if g[27:42].strip() != username
                              ]
                         else:  
                              print(f"ERROR: Account {username} not found for deletion in {line}")

                    # Sell - 03
                    elif code == "03":
                         game_name = line[3:29].strip()
                         seller = line[29:45].strip()
                         price = float(line[45:52].strip())
                        # format for selling available game
                         entry = f"{game_name:<26}  {seller:<15} {price:06.2f}"
                         self._available_games.append(entry)

                    # Buy - 04
                    elif code == "04":
                         game_name = line[3:29].strip()
                         seller = line[29:45].strip()
                         buyer = line[45:61].strip()

                         buyer_acc = self._find_account(buyer)
                         seller_acc = self._find_account(seller)

                         # find price of game from available games
                         price = 0.0
                         for game_line in self._available_games:
                              if game_line[0:26].strip() == game_name and game_line[27:42].strip() == seller:
                                   price = float(game_line[43:49].strip())
                                   break
                         if buyer_acc and seller_acc:
                              buyer_acc._credit -= price
                              seller_acc._credit = min(999999.00, seller_acc._credit + price)

                              # Format
                              col_entry = f"{game_name:<25}  {buyer:<15}"
                              self._games_collection.append(col_entry)
                         else:
                              print(f"ERROR: Invalid buyer/seller in buy transaction {line}")

                    # Refund - 05
                    elif code == "05":
                         buyer = line[3:18].strip()
                         seller = line[19:34].strip()
                         credit = float(line[35:44].strip())

                         buyer_acc = self._find_account(buyer)
                         seller_acc = self._find_account(seller)

                         if buyer_acc and seller_acc:
                            seller_acc._credit -= credit
                            buyer_acc._credit = min(999999.00, buyer_acc._credit + credit)      
                         else:
                              print(f"ERROR: invalid buyer/seller in refund {line}")                   

                    # Add credit - 06
                    elif code == "06":
                         username = line[3:18].strip()
                         credit = float(line[22:31].strip())
                         acc = self._find_account(username)
                         if acc:
                              acc._credit = min(999999.00, acc._credit + credit)
                         else:
                              print(f"ERROR: Account {username} not found for add-credit")
             return True
          except FileNotFoundError:
               print(f"ERROR! {self._merged_transactions_file} not found")
               return False
          except Exception as e:
               print(f"ERROR! Failed applying transaction: {e}") 
               return False
        


    # Writes updated accounts, available games, and collections
    def write_out_files(self):
        try: 
             # Write current user accounts
             with open(self._account_files, "w") as f:
                  for acc in self._user_accounts:
                    f.write(f"{acc._username:<15} {acc._type:<2} {acc._credit:09.2f}\n")
                  f.write("END\n")

             # write available games
             with open(self._available_games_files, "w") as f: 
                  for game_line in self._available_games:
                       f.write(f"{game_line}\n")
                  f.write("END\n")

             # write game collection
             with open(self._games_collection_file, "w") as f:
                  for col_line in self._games_collection:
                       f.write(f"{col_line}\n")
                  f.write("END\n")

             return True
        except Exception as e:
          print(f"ERROR! Failed writing output files: {e}")
          return False


    # Returns True if applying transaction would cause negative balance otherwise it is false
    def check_negative_balances(self, transaction):
     #    parts = transaction.split()
     #    if not parts:
     #         return False

        code = transaction[0:2]

        # 05 - Seller lose credit
        if code == "05":
               seller = transaction[19:34].strip()
               amount = float(transaction[35:44].strip())
               seller_acc = self._find_account(seller)

               if seller_acc and (seller_acc._credit - amount) < 0:
                    print(f"ERROR: Negative balance prevented for seller {seller} on refund")
                    return True

        # 04 - buyer loses game price

        elif code == "04":
               game_name = transaction[3:29].strip()
               seller = transaction[29:45].strip()
               buyer = transaction[45:61].strip()
               buyer_acc = self._find_account(buyer) 

               price = 0.0
               for game_line in self._available_games:
                    if (
                         game_line[0:26].strip() == game_name 
                         and game_line[27:42].strip() == seller):

                         price = float(game_line[43:49].strip())
                         break
               
               if buyer_acc and (buyer_acc._credit - price) < 0:
                    print(f"ERROR: Negative balance prevented for buyer {buyer} on purchase")
                    return True
          
        return False
    
    def check_unique_usernames(self, username):
        # checks if new username is unique among account that exist. Shows error if not
                for accs in self._user_accounts:
                    if accs._username == username:
                        print(f"ERROR: Username {username} already exists!") 
                        return False 
                return True