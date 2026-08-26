<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=Personal%20Journal%20Manager&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=A%20Python%20File%20Handling%20plus%20OOP%20Console%20Project&descAlignY=55&descSize=18" width="100%"/>

<img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&size=24&pause=1000&color=F75C7E&center=true&vCenter=true&width=600&lines=Menu-Driven+Journal+App+in+Python;File+Handling+%2B+Exception+Handling;Built+with+OOP+Principles;Red+%26+White+Skill+Education+Project" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OOP](https://img.shields.io/badge/Paradigm-OOP-00599C?style=for-the-badge&logo=codefactor&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-2ea44f?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

<br/>

[![Watch Demo](https://img.shields.io/badge/▶%20Watch%20Demo%20Video-4285F4?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1YV1vlT-3mw4UkBNgg-uscpgH5oj9foln/view?usp=sharing)

</div>

---

## 📖 Overview

**Personal Journal Manager** is a menu-driven Python console application that lets users maintain a personal journal — writing, viewing, searching, and deleting entries — all stored in a plain text file (`journal.txt`).

The project was built as **Project 6: File Operator** for **Red & White Skill Education**, with the goal of demonstrating strong command over **file handling**, **exception handling**, and **Object-Oriented Programming (OOP)** in Python.

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=6,11,20&height=3&width=100%25" width="100%"/>
</div>

---

## 🎬 Demo Video

<div align="center">

Watch the full walkthrough of the Personal Journal Manager in action — adding, viewing, searching, and deleting journal entries.

[![Watch the Demo](https://img.shields.io/badge/▶️%20Click%20to%20Watch%20on%20Google%20Drive-FF4136?style=for-the-badge&logo=googledrive&logoColor=white)](https://drive.google.com/file/d/1YV1vlT-3mw4UkBNgg-uscpgH5oj9foln/view?usp=sharing)

</div>

---

## 🎯 Learning Objectives

- ✅ Understand and implement file handling operations (read, write, append)
- ✅ Use different file modes (`r`, `w`, `a`, `x`) and explain their impact
- ✅ Perform I/O operations (reading from and writing to files)
- ✅ Handle exceptions such as `FileNotFoundError`, `PermissionError`, `FileExistsError`
- ✅ Apply OOP principles to structure the entire application

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1️⃣ | **Add a New Entry** | Appends a timestamped journal entry to `journal.txt`, creating the file if it doesn't exist |
| 2️⃣ | **View All Entries** | Displays every saved journal entry, with graceful handling if the file is missing or empty |
| 3️⃣ | **Search for an Entry** | Searches all entries by keyword or date and prints matching results |
| 4️⃣ | **Delete All Entries** | Clears the journal after explicit user confirmation (`yes`/`no`) |
| 5️⃣ | **Exit** | Cleanly exits the menu-driven program |

---

## 🏗️ OOP Structure

- A single `JournalManager` class encapsulates all functionality
- Each menu option is handled by its own **instance method**:
  - `add_journal()`
  - `view_journal()`
  - `search_journal()`
  - `delete_journal()`
  - `Menu_Driven()` — drives the main menu loop using Python's `match-case`

---

## 🛡️ Exception Handling

Robust handling of invalid file operations ensures the app never crashes on bad input or missing files:

```python
except FileNotFoundError as e:
    print("No journal entries found.", e)
except PermissionError as e:
    print("Permission denied. Unable to read the journal file.", e)
except FileExistsError as e:
    print("File already exists. Unable to read the journal file.", e)
```

---

## 💻 Example Console Interaction

<details>
<summary><b>🟢 Welcome Menu</b></summary>

```
Welcome to Personal Journal Manager!
Please select an option:

1. Add a New Entry
2. View All Entries
3. Search for an Entry
4. Delete All Entries
5. Exit
```
</details>

<details>
<summary><b>📝 Add a New Entry</b></summary>

```
User Input: 1

Enter your journal entry:
Today was a productive day. I learned about file handling in Python.

Entry added successfully!
```
</details>

<details>
<summary><b>📚 View All Entries</b></summary>

```
User Input: 2

Your Journal Entries:
--------------------------------------
[2024-12-25 10:00:00]
Today was a productive day. I learned about file handling in Python.

[2024-12-24 18:00:00]
Had a great session on OOP concepts!
```
</details>

<details>
<summary><b>🔍 Search for an Entry</b></summary>

```
User Input: 3

Enter a keyword or date to search: productive

Matching Entries:
--------------------------------------
[2024-12-25 10:00:00]
Today was a productive day. I learned about file handling in Python.
```
</details>

<details>
<summary><b>🗑️ Delete All Entries</b></summary>

```
User Input: 4

Are you sure you want to delete all entries? (yes/no): yes
All journal entries have been deleted.
```
</details>

<details>
<summary><b>🚪 Exit</b></summary>

```
User Input: 5

Thank you for using Personal Journal Manager. Goodbye!
```
</details>

---

## 📂 Project Structure

```
File-Operator-Project/
├── main.py         # Core application (JournalManager class)
├── journal.txt     # Auto-generated file storing journal entries
└── README.md       # Project documentation
```

---

## ⚙️ Technical Specifications

- Operates only on `.txt` files
- Journal entries are stored in `journal.txt`
- Every entry includes a **timestamp** and **user input**
- Clear, descriptive error messages are shown for all invalid actions

---

## 🚀 Getting Started

```bash
# Clone the repository
git clone https://github.com/PalAnghan/File_Operator-Project.git

# Move into the project folder
cd File_Operator-Project/File-Operator-Project

# Run the program
python main.py
```

---

## 🧰 Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Datetime](https://img.shields.io/badge/-datetime%20module-4B8BBE?style=flat-square&logo=python&logoColor=white)
![File I/O](https://img.shields.io/badge/-File%20I%2FO-FFD43B?style=flat-square&logo=files&logoColor=black)

</div>

---

## 👨‍💻 Author

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=egg&color=gradient&customColorList=6,11,20&height=140&section=header&text=Meet%20the%20Developer&fontSize=32&fontColor=ffffff&fontAlignY=45" width="100%"/>

<br/>

<table align="center">
<tr>
<td align="center" width="180">
<img src="https://github.com/PalAnghan.png" width="150" height="150" style="border-radius:50%;border:4px solid #A78BFA;" alt="Pal Anghan"/>
</td>
<td align="left">

## &nbsp;Pal Anghan

<img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&size=15&pause=1200&color=A78BFA&vCenter=true&width=480&lines=Final-Year+BCA+Student;Python+%2B+AI-ML+Enthusiast;Open+to+Internships+and+Entry-Level+Roles" alt="Typing SVG"/>

&nbsp;&nbsp;📍 Surat, Gujarat, India &nbsp;•&nbsp; 🎓 ITM SLS Baroda University

</td>
</tr>
</table>

<br/>

<p align="center">
<a href="https://linkedin.com/in/pal-anghan">
<img src="https://img.shields.io/badge/LinkedIn-Connect%20with%20me-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>
&nbsp;
<a href="mailto:palanghan8@gmail.com">
<img src="https://img.shields.io/badge/Gmail-palanghan8%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"/>
</a>
</p>

<p align="center">
<a href="https://github.com/PalAnghan">
<img src="https://img.shields.io/badge/GitHub-%40PalAnghan-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
</a>
&nbsp;
<img src="https://img.shields.io/badge/Status-Open%20to%20Work-2ea44f?style=for-the-badge&logo=briefcase&logoColor=white" alt="Open to Work"/>
</p>

<br/>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=6,11,20&height=3&width=100%25" width="100%"/>

</div>

<div align="center">

### ⭐ If this project helped you, consider giving it a star!

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=150&section=footer&text=Thanks%20for%20visiting!&fontSize=22&fontColor=ffffff&fontAlignY=80" width="100%"/>

</div>
