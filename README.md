# 🔐 Graphical Password Authentication System

## 📌 Overview

The **Graphical Password Authentication System** is a secure authentication application developed using **Python, Tkinter, and PIL (Python Imaging Library)**.

Instead of using traditional text passwords, this system allows users to create passwords by selecting specific points on an image. During login, the user must click the same points within an allowed tolerance range to successfully authenticate.

This project demonstrates the concept of **graphical password authentication** to improve usability and security.

---

# 🎯 Objectives

- To develop an alternative authentication method to text passwords.
- To provide secure image-based password verification.
- To implement coordinate-based password matching.
- To create an interactive graphical user interface.
- To improve user experience through visual authentication.

---

# ✨ Features

✅ User Registration System  
✅ Graphical Password Creation  
✅ Image-Based Authentication  
✅ Coordinate Point Selection  
✅ Secure Login Verification  
✅ Tolerance-Based Matching  
✅ Interactive GUI Application  
✅ Lightweight and Easy to Use  
✅ Local User Data Storage  

---

# 🛠️ Technologies Used

| Technology | Usage |
|------------|-------|
| Python | Application Development |
| Tkinter | Graphical User Interface |
| PIL / Pillow | Image Processing |
| JSON | Data Storage |
| File Handling | User Management |

---

# 📂 Project Structure

```
GraphicalPasswordAuthentication/
│
├── app.py
│   └── Main Python application
│
├── sample.jpg
│   └── Authentication image
│
├── users.txt
│   └── Stores registered user password coordinates
│
└── README.md
    └── Project documentation
```

---

# ⚙️ Installation and Setup

## Step 1: Clone Repository

```bash
git clone https://github.com/your-username/Graphical-Password-Authentication-System.git
```

---

## Step 2: Open Project Folder

```bash
cd Graphical-Password-Authentication-System
```

---

## Step 3: Install Required Packages

Install Pillow library:

```bash
pip install pillow
```

---

# ▶️ Running the Application

Run the program using:

```bash
python app.py
```

The application window will open.

---

# 📖 Application Workflow

## 🔹 Registration Process

1. Enter username.
2. Click on the **Register** button.
3. Select an image.
4. Click three different points on the image.
5. The selected coordinates are stored as the graphical password.

Example:

```
User Password:

Point 1 → (120,80)
Point 2 → (250,160)
Point 3 → (400,220)
```

---

## 🔹 Login Process

1. Enter registered username.
2. Click on the **Login** button.
3. Select the same image.
4. Click the previously selected points.
5. System compares the entered coordinates with stored coordinates.

If matched:

```
Authentication Successful
```

If not matched:

```
Authentication Failed
```

---

# 🔐 Security Mechanism

The system uses:

### Coordinate-Based Matching

The password is stored as image coordinates instead of text.

Example:

```
Stored Password:

[(100,150),
 (250,200),
 (350,300)]
```

During login, entered points are compared.

---

### Tolerance Handling

A small tolerance value is used to handle slight mouse movement differences.

Example:

```
Allowed Difference = 25 pixels
```

This improves authentication accuracy.

---

# 🖥️ User Interface

The application provides:

- Username input field
- Registration button
- Login button
- Image display area
- Point selection interface

---

# 📸 Screenshots

Add your project screenshots here:

```
screenshots/

├── registration.png
├── login.png
└── success.png
```

---

# 📊 Advantages

- More memorable than text passwords.
- Reduces password guessing attacks.
- Simple and user-friendly.
- Visual authentication improves usability.
- Easy to implement and maintain.

---

# ⚠️ Limitations

- Requires remembering selected image points.
- Accuracy depends on user selection.
- Current version uses local file storage.
- Not connected to a database.

---

# 🚀 Future Enhancements

Future improvements:

- Add database support (MySQL/MongoDB).
- Encrypt stored password data.
- Add multiple image support.
- Add user profile management.
- Implement CAPTCHA protection.
- Add face/fingerprint authentication.
- Improve security using hashing algorithms.

---

# 🧪 Testing

The system was tested for:

✔ User registration  
✔ Image loading  
✔ Password creation  
✔ Login authentication  
✔ Incorrect password handling  

---

# 👩‍💻 Developer

**Manvitha**

---

# 📜 License

This project is developed for educational purposes.

---

# ⭐ Acknowledgement

Thanks to Python open-source libraries:

- Tkinter
- Pillow (PIL)

for providing tools to develop this project.
