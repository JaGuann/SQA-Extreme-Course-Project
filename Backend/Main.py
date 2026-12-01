from Backend import Backend
        

if __name__ == "__main__":
    backend = Backend()
    data_dir = backend._data_dir

    # We backup original data files in memory so manual test doesnt alter them permanentaly 
    data_files = [
        f"{data_dir}/currentaccounts.txt",
        f"{data_dir}/availablegames.txt",
        f"{data_dir}/gamescollection.txt",
    ]
    backups = {} 

    for fname in data_files:
        try:
            with open(fname, "r") as f:
                backups[fname] = f.read()
        except FileNotFoundError:
            pass
        
    try:
        # Testing read_old_files: 1
        if backend.read_old_files():
            print("Accounts loaded:") # loading accounts
            for accs in backend._user_accounts:
                print(f"{accs._username} | {accs._type} | {accs._credit:.2f}")

            print("\nAvailable games loaded:") # loading available games
            for games in backend._available_games:
                print(f"{games}") 

            print("\nGame collection loaded:") # loading game collection
            for col in backend._games_collection:
                print(f"{col}") 

        # Testing unique_usernames: 2
        unique_user = input("\nEnter a username for uniqueness: ").strip()
        if backend.check_unique_usernames(unique_user):
            print(f"Success! {unique_user} is avaliable.")

        print(f"Test for duplicate uesrname ('fulluser'):")
        backend.check_unique_usernames("fulluser")

        # Testing check_negative_balances: 3
        valid_refund = "05        fulluser        seller01      1.00"
        invalid_refund = "05        fulluser        seller01      99.00"
        print(f"\nValid refund: ($1.00 from seller01) causes negative balance {backend.check_negative_balances(valid_refund)}")
        print(f"Invalid refund: ($99.00 from seller01) causes negative balance {backend.check_negative_balances(invalid_refund)}")


        # Testing merge_transaction_files: 4
        # will be using Backend/Test/data/daily1.txt
        with open(f"{data_dir}/daily1.txt", "w") as f:
            f.write("\n06 buyer01         BS 000025.00\n")
            f.write("01 newuser01       BS 000050.00\n")
            f.write("00                             \n")
        print(f"\nmerge_daily_transaction returned: {backend.merge_daily_transactions()}") 

        # Testing apply_transactions: 5
        print(f"\napply_transaction returned: {backend.apply_transactions()}")
        print("Accounts updated in memory:")
        for accs in backend._user_accounts:
            print(f" Username: {accs._username} | {accs._type} | {accs._credit:.2f}")

        # Testing write_out_files: 6
        print(f"\nwrite_out_files() returned: {backend.write_out_files()}")

    # We restore original data files
    finally:
        for fname, og_data in backups.items():
            with open(fname, "w") as f:
                f.write(og_data)
        print("\n[Cleanup] Restored original data files")