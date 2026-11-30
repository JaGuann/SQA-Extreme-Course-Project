from account import Account
class Backend:
    def __init__(self, user_accounts=None, available_games=None, games_collection=None):
        self._user_accounts = user_accounts if user_accounts is not None else[]
        self._available_games = available_games if available_games is not None else[]
        self._games_collection = games_collection if games_collection is not None else[]
        self._data_dir = "Backend/Test/data"

    # Merge daily transaction files into merged_transaction.txt
    def merge_daily_transactions(self):
        daily_files = [
             f"{self._data_dir}/daily1.txt",
             f"{self._data_dir}/daily2.txt",
            f"{self._data_dir}/daily3.txt",
        ]
        merged_file = f"{self._data_dir}/merged_transactions.txt"

        try :
             with open(merged_file, "w") as out_f:
                  for filepath in daily_files:
                       try:
                            with open(filepath, "r") as in_f:
                                 for line in in_f:
                                      clean_line = line.rstrip("\n")
                                      # Individual END markers skipped until all files are merged
                                      if clean_line.startswith("00") or clean_line.startswith("END") or not clean_line.strip():
                                           continue
                                      out_f.write(clean_line + "\n")
                       except FileNotFoundError:
                            # Skip any daily file that is not present
                            continue
                        # Write final end-of-session transaction line
                       out_f.write("00 \n")
                  return True
        except Exception as e:
                print(f"ERROR! Failed to merge daily transactions: {e}")
                return False


    # Reads current_accounts.txt avaliablegames.txt and gamecollection into memory lists
    def read_old_files(self):
        self._user_accounts.clear()
        self._available_games.clear()
        self._games_collection.clear()
                # fileCA = "FrontEnd B/FrontEnd B/app/currentaccounts.txt"
        try: # opens the file and reads it this for currentaccounts.txt
            with open(f"{self._data_dir}/currentaccounts.txt", "r") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if line.startswith("END") or not line.strip():
                        break
                    username = line[0:15].strip()
                    acc_type = line[16:18].strip()
                    credit = float(line[19:28].strip())
                    # Pass in type username and credit to match Account.__init__
                    self._user_accounts.append(Account(username, acc_type, credit))

            # avaliablegames.txt
            with open(f"{self._data_dir}/avaliablegames.txt", "r") as f:
                for line in f:
                    if line.startswith("END") or not line.strip():
                        break
                self._available_games.append(line)

            # gamescollection.txt
            with open(f"{self._data_dir}/gamescollection.txt", "r") as f:
                for line in f:
                    if line.startswith("END") or not line.strip():
                        break
                self._available_games.append(line)
                
            return True
        except Exception as e:
            print(f"ERROR! Fatal error reading : {e}")
    
    def apply_transactions(self):
        return


    # Writes updated accounts, available games, and collections
    def write_out_files(self):
        return
    
    def check_negative_balances(self, transaction):
        return
    
    def check_unique_usernames(self, username):
        # checks if new username is unique among account that exist. Shows error if not
                for accs in self._user_accounts:
                    if accs._username == username:
                        print(f"ERROR: Username {username} already exists!") 
                        return False 
                return True