🔐 Password Manager

A simple desktop Password Manager built with Python and Tkinter.

The application allows users to generate random passwords, save website credentials locally in a JSON file, and search for previously saved passwords through a graphical user interface.

✨ Features
🔑 Generate random passwords
🌐 Store website credentials
📧 Store email/username
💾 Save credentials locally using JSON
🔎 Search for saved credentials by website
📋 Retrieve saved email and password
🖥️ Simple graphical user interface using Tkinter
🧹 Automatically clear website and password fields after saving
⚠️ Displays messages when required fields are missing or data cannot be found
🛠️ Technologies Used
Python
Tkinter – Graphical User Interface
JSON – Local data storage
Random – Password generation
OS – File path and resource management
📂 Project Structure
Password-Manager/
│
├── main.py
├── data.json
├── logo.png
└── README.md
🎯 How It Works
1. Generate a Password

Click the Generate Password button to create a random password containing:

Uppercase letters
Lowercase letters
Numbers
Special characters

The generated password is automatically inserted into the password field.

2. Save a Password

Enter:

Website
Email/Username
Password

Then click Save Password.

The credentials are stored locally in data.json.

Example data structure:

{
    "example.com": {
        "Email": "user@example.com",
        "Password": "GeneratedPassword123!"
    }
}
3. Search for a Password

Enter the website name and click Search.

If the website exists in the saved data, the application displays the associated email/username and password.

If the website cannot be found, the application displays a notification.

💾 Data Storage

The application uses a JSON file to store credentials locally.

When new credentials are saved, existing data is loaded and updated rather than overwritten.

This allows multiple website credentials to be stored in the same file.

🚀 How to Run
1. Clone the repository
git clone <your-repository-url>
2. Navigate to the project directory
cd password-manager-python
3. Run the application
python main.py

Make sure logo.png is located in the same directory as the Python file.

📸 Application Workflow
Enter Website
      ↓
Enter Email / Username
      ↓
Generate Password
      ↓
Save Password
      ↓
Credentials stored in JSON
      ↓
Search Website
      ↓
Retrieve saved credentials
🎓 Learning Outcomes

This project helped me practice:

Building desktop applications with Tkinter
Creating and managing GUI widgets
Handling button events and callbacks
Generating random data
Working with Python lists
Using random.choice() and random.shuffle()
Reading and writing JSON files
Updating existing JSON data
Handling FileNotFoundError
Working with dictionaries and nested dictionaries
Validating user input
Using os.path for file management
Structuring a Python application into separate functions
🔮 Future Improvements

Possible improvements for future versions:

🔒 Encrypt stored passwords instead of storing them as plain text
👁️ Add a show/hide password option
📋 Add a button to copy passwords to the clipboard
🗑️ Add functionality to delete saved credentials
✏️ Add functionality to edit existing credentials
🔍 Improve search functionality
🔐 Add a master password for accessing the application
🛡️ Use a secure password hashing/encryption approach
📦 Package the application as a standalone executable
⚠️ Security Note

This project is primarily intended for learning Python, GUI development, JSON handling, and basic password-management concepts.

Passwords are currently stored in a local JSON file and are not encrypted.

Therefore, this application should not be used to store real sensitive credentials without implementing proper encryption and secure credential management.

👩‍💻 Author

Nandhitha

Built as part of my Python learning journey and hands-on application projects.