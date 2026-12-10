# IS 3020 Final Project

## Student and Project Information

- Student name: Jontia Davis
- GitHub username: esq-edav
- Project title: The Barn Track
- Application purpose: To help horse owners and small barn managers log and keep track overall horse health needs. 

## How to Run the Application
- Requires Python 3 (tested on Python 3.14).
- Make sure 'barn_track.py' and the 'data/' folder ('horses.csv' and 'expenses.csv') are in the same project directory in Pycharm
- Open 'barn_track.py', click the green Run button, and enter menu options 1 through 8.
Explain the required Python version, required files, and the exact steps for starting the application in PyCharm.

## Major Features
- View all horses and their care schedules.
- Look up one horse and see its expense history and total cost.
- Add a new horse to the barn list
- Update check-up dates and medicine notes
- Add individual maintenance expenses with number validation.
- List horses with appointments due before a chosen date.
- Calculate total maintenance expenses across the whole barn
- Save all updates to CSV files on exit.
  List the major user-facing features implemented in the final application.

## Python Concepts Used
- Functions to organize each menu option
- Lists and dictionaries to store horse and expense records
- Conditionals (if/elif/else) for menu choices, name matching, and date checks
- Loops (while and for) for the main menu, searching records, and summing totals
- CSV file persistence (csv.DictReader and csv.DictWriter) to load and save data
- Exceptions handling (try/except) for missing CSV files and invalid number inputs.

Explain how the application uses functions, collections, conditionals, loops, file persistence, and exception handling.

## Data Files
- data/horses.csv: Stores name, breed_workload, medicine_notes, last_checkup, and next_appointment
- data/expense.csv: Stores horse_name, date, expense_type, and amount

Describe each CSV or JSON file and provide a brief explanation of its fields.

## Testing Summary
- Tested all menu options (1-8) in PyCharm, including adding a horse, updating care, filtering appointments, and saving on exit.
- Tested invalid input by entering letters for an expense amount and confirmed try/except caught the error without crashing.

Describe the major scenarios tested, including invalid input and file-related errors.

## AI Use
- AI was used during the final stage to add section comments, one-line docstrings to each function in barn_track.py and organize
- README.md and AI_USAGE.md
Complete `AI_USAGE.md` and summarize the most important AI-assisted improvements here.
