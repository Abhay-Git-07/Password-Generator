# 🔐 Password Generator

A command-line Password Generator built with Python that creates random passwords based on user preferences.
Users can choose whether to include uppercase letters, numbers, and special characters while generating secure passwords of a custom length.

## ✨ Features

* Generate random passwords of a custom length.
* Optional uppercase letters.
* Optional numbers.
* Optional special characters.
* Input validation for password length and user choices.
* Randomly shuffles the generated password for improved randomness.
* Generate multiple passwords without restarting the program.

## 🛠️ Technologies Used

* Python 3
* `random` module

## 🚀 How to Run

1. Clone this repository:

```bash
git clone  https://github.com/Abhay-Git-07/Password-Generator.git
```

2. Open the project folder.
3. Run the program:

```bash
python password_generator.py
```
---
## 📸Sample Output

```text
Enter how long you want your password : 10
You want your password to contain uppercase letters?(y/n) n
You want your password to contain numbers?(y/n) y
You want your password to contain special characters?(y/n) y
Here is your password : 0%jdw%3jiy
Do you want to choose another password?(y/n) y
Enter how long you want your password : 23
You want your password to contain uppercase letters?(y/n) y
You want your password to contain numbers?(y/n) y
You want your password to contain special characters?(y/n) y
Here is your password : &0&qlryc2cFhMstf%#ms#z#
Do you want to choose another password?(y/n) n
Thanks for using password generator..
```

## 📚 What I Learned

Through this project, I practiced:

* Using Python's `random.choice()` and `random.shuffle()`.
* Working with lists and converting them into strings using `"".join()`.
* Writing and organizing code using functions.
* Validating user input with `try`/`except`.
* Building algorithms step by step instead of writing everything at once.
* Thinking about edge cases and improving program reliability.

## 🔮 Future Improvements

* Allow users to specify the exact number of uppercase letters, numbers, and special characters.
* Add lowercase letter selection as an option.
* Analyze password strength.
* Copy generated passwords directly to the clipboard.
* Save generated passwords to a file (optional).
* Create a GUI version using Tkinter.

---

## 👨‍💻 Author
**Abhay Chauhan**

---

This project is part of my Python learning journey toward Artificial Intelligence and Machine Learning. Each project is built from scratch to strengthen my programming fundamentals and problem-solving skills.

---
## 🤝 Feedback

I'm still learning, so any suggestions or feedback are always welcome. If you have ideas to improve this project, feel free to open an issue or submit a pull request.

---

⭐ If you found this project helpful, consider giving it a star!