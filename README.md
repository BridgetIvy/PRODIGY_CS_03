# Password Strength Checker

A python-based password strength evaluation tool developed as part of my cybersecurity internship.
This program analyzes a user-provided password and determines its strength based on multiple security criteria.

## Features

- Checks minimum length
- Detects uppercase and lowercase letters
- Detects numbers
- Detects special characters
- Prevents empty input
- Provides strength classification (weak / moderate / strong)

## how It Works

The program evaluates the password using a scoring system:
- +1 for sufficient length
- +1 for uppercase characters
- +1 for lowercase characters
- +1 for digits
- +1 for special characters
Based on the total score, the password is classified accordingly.

## Technologies Used

- Python 3
- Regular Expressions (re module)

## How to Run

1. Clone to repository: git clone: https://github.com/BridgetIvy/PRODIGY_CS_03.git

2. Navigate into the folder: cd PRODIGY_CS_03

3. Run the program: python password_checker.py


## Example

==============================
Password Strength Evaluation

Enter a password to evaluate: Sup3rSecureP@ss2080
Strength: Strong


## Author 

Bridget Yisa
cybersecurity Intern
