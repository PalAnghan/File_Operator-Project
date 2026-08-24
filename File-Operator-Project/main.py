from datetime import datetime 

class JournalManager:
     
     
    def add_journal(self):
         
         enter_journal = input("\nEnter your journal entry: \n")
         date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

         with open("journal.txt", "a") as file:      
            file.write(f"[{date_str}]\n{enter_journal}\n\n")

         print("Entry added successfully!")
     
    def view_journal(self):

         try:
             with open("journal.txt", "r") as file:
                 content = file.read()
                 if content.strip():
                     
                     print("Your Journal Entries:")
                     print("--------------------------------------")
                     print(content)
                 else:
                     print("No journal entries found. Start by adding a new entry!")
         except FileNotFoundError as e:
                print("No journal entries found.", e)
         except PermissionError as e:
                print("Permission denied. Unable to read the journal file.", e)
         except FileExistsError as e:
                print("File already exists. Unable to read the journal file.", e)
     
    def search_journal(self):
            search_term = input("Enter a keyword or date to search: ")
            try:
                with open("journal.txt", "r") as file:
                    content = file.read()

                    if not content.strip():

                        print("No journal entries found. Start by adding a new entry!")

                    else:
                        entries = content.strip().split("\n\n")
                        found = False

                        for entry in entries:
                            if search_term.lower() in entry.lower():
                                if not found:
                                    print(f"Matching Entries for '{search_term}':")
                                    print("--------------------------------------")

                                print(entry)
                                print()
                                found = True

                        if not found:
                            print(f"No entries were found for the keyword: {search_term}")
            except FileNotFoundError as e:
                    print("No journal entries found.", e)
            except PermissionError as e:
                    print("Permission denied. Unable to read the journal file.", e)
            except FileExistsError as e:
                    print("File already exists. Unable to read the journal file.", e)
     
    def delete_journal(self):
            confirmation = input("Are you sure you want to delete all journal entries? (yes/no): ")
            if confirmation.lower() == "yes":
                try:
                    with open("journal.txt", "w") as file:
                        file.write("")
                    print("All journal entries have been deleted.")
                except FileNotFoundError as e:
                        print("No journal entries found.", e)
                except PermissionError as e:
                        print("Permission denied. Unable to delete the journal file.", e)
                except FileExistsError as e:
                        print("File already exists. Unable to delete the journal file.", e)
            else:
                print("Deletion canceled.")
    '''
    def delete_journal(self):
        confirmation = input(
            "Are you sure you want to delete all journal entries? (yes/no): "
            )

        if confirmation.lower() == "yes":
            try:
                os.remove("journal.txt")
                print("All journal entries have been deleted.")

            except FileNotFoundError:
                print("No journal entries to delete.")

            except PermissionError:
                print("Permission denied. Unable to delete the journal file.")

        else:
            print("Deletion canceled.")

     '''
    
    def Menu_Driven(self):
         print("Welcome to Personal Journal Manager!")
         while True:
             
             print("Please select an option: ")
             print("\n1. Add a New Entry")
             print("2. View All Entries")
             print("3. Search for an Entry")
             print("4. Delete All Entries")
             print("5. Exit")
             try:
                choice = int(input("User Input: \n"))

                match choice:
                    case 1:
                            self.add_journal()
                    case 2:
                            self.view_journal()
                    case 3:
                            self.search_journal()
                    case 4:
                            self.delete_journal()
                    case 5:
                        print("Thank you for using Personal Journal Manager. Goodbye!")
                        break
                    case _:
                        print("Invalid choice. Please try again.")
             except ValueError:
                print("Invalid input. Please enter a number between 1 and 5.")

Person = JournalManager()
Person.Menu_Driven()
