import sys
from Backend import Backend
        
def main():

    # python main.py (accounts), (available_games), (games_collection) (daily1, daily2, etc) (merged_out)
    if len(sys.argv) >= 5:
         account_file = sys.argv[1].strip()
         available_games_file = sys.argv[2].strip()
         games_collection_file = sys.argv[3].strip()
         daily_input = sys.argv[4].strip()
         merged_file = sys.argv[5].strip() if len(sys.argv) >= 6 and sys.argv[5].strip() else "merged_transactions.txt"
    else: 
        account_file = input("Enter Current User Accounts file path: ").strip()
        available_games_file = input("Enter Available Games file path: ").strip()
        games_collection_file = input("Enter Games Collection file path: ").strip()
        daily_input = input(
            "Enter Daily Transaction file paths to merge seperate by comma: "
        ).strip()
        merged_file = input(
            "Enter Merged Daily Transactions output file path default is merged_transactions.txt: "
        ).strip()

        if not merged_file:
            merged_file = "merged_transactions.txt"

    daily_files = [p.strip() for p in daily_input.split(",") if p.strip()]

    backend = Backend(
        account_files=account_file,
        available_games_files=available_games_file,
        games_collection_file=games_collection_file,
        merged_transactions_files=merged_file,
        daily_files=daily_files
    ) 

    if not backend.merge_daily_transactions():
        sys.exit(1)

    if not backend.read_old_files():
        sys.exit(1)

    if not backend.apply_transactions():
            sys.exit(1)

    if not backend.write_out_files():
            sys.exit(1)  

    print("Back End processing completed successfully.")

if __name__ == "__main__":
     main()