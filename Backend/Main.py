from Backend import Backend
        

if __name__ == "__main__":
    backend = Backend()
    # Render in currentaccounts.txt files 
    if backend.read_old_files():
        print("Loading accounts: ")
        for accs in backend._user_accounts:
            print(f"Username: {accs._username} | {accs._type} | {accs._credit:.2f}")

    # find if in currentaccounts.txt that a username is unique or not
    user_unique = input("Enter username for uniqueness: ").strip()

    if backend.check_unique_usernames(user_unique):
        print(f"Success! {user_unique} is avaliable.")
    
