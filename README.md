Password Strength Checker

A simple Python tool by Moatasim that checks if your password is strong or weak.
It analyzes entropy, common patterns, and character variety to give a clear strength verdict.

🎯 Purpose

This tool helps you:

Check whether your password is strong or weak

Understand why it is weak

Get clear, practical suggestions to make it stronger

⚙️ Features

Detects use of lowercase, uppercase, digits, and symbols

Checks for common passwords

Detects repeated and sequential patterns (like aaaa or 1234)

Estimates password entropy

Prints STRONG or NOT STRONG verdict with reasons and suggestions

🧠 Strength Logic

A password is considered strong if:

Length ≥ 12

Entropy ≥ 60 bits

No common, repeated, or sequential patterns found

Otherwise, it’s marked Not Strong.

🖥️ Installation & Usage
1. Clone or download
git clone https://github.com/yourusername/password-strength-checker.git
cd password-strength-checker

2. Run the tool

Interactive mode:

python3 password_strength_checker.py


(Password input is hidden for privacy)

Direct command:

python3 password_strength_checker.py "YourPassword123!"

🧩 Example Output
Password Strength Checker
Type your password. It will not show on screen.

Enter password: ************

RESULT: NOT STRONG
Reason: Not strong: short (<8), low entropy
Length: 7
Classes used: lower, digits
Estimated entropy: 28.74 bits

Suggestions:
 - Use length 12 or more
 - Mix upper, lower, digits, symbols
 - Use a passphrase of 3-4 random words (easy to remember, long)
 - Avoid common words and repeated/sequential patterns
 - Use a password manager to generate and store unique passwords

🧰 Dependencies

No external libraries required.
Runs on any standard Python 3 installation.

🧑‍💻 Author

Moatasim
Built with clarity and practicality in mind.

📜 License

MIT License — free to use and modify with credit.
