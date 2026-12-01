# 🏦 Banking Management System | Java OOP

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Java-17%2B-orange?style=for-the-badge&logo=openjdk&logoColor=white](https://img.shields.io/badge/Java-17%2B-orange?style=for-the-badge\&logo=openjdk\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/OOP-Implemented-blue?style=for-the-badge](https://img.shields.io/badge/OOP-Implemented-blue?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Project-Academic-success?style=for-the-badge](https://img.shields.io/badge/Project-Academic-success?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)" />
\</p>

\<p align="center">
&#x20; A console-based Banking Management System developed using Java and Object-Oriented Programming principles to manage customers, bank accounts, financial transactions, and loan applications.
\</p>

---

## 📌 Project Overview

The **Banking Management System** is a Java-based console application designed to simulate essential banking operations through an interactive menu-driven interface.

The application allows users to register customers, create savings and current accounts, deposit and withdraw money, apply for loans, and view account information.

It demonstrates practical implementation of **Encapsulation, Inheritance, Abstraction, Polymorphism, Association, and Aggregation** in Java.

## 👨‍🎓 Student Information

| Details                | Information                      |
| ---------------------- | -------------------------------- |
| **Student Name**       | PRAGADHEESHWAR D                 |
| **Register Number**    | 717825F140                       |
| **Course Code**        | 23CSR306                         |
| **Course Title**       | JAVA PROGRAMMING                 |
| **Year / Department**  | II / Information Technology      |
| **Semester / Section** | III / A                          |
| **Assignment**         | Assignment II – OOP Mini Project |
| **Specification**      | 6 – Banking Management System    |

## ✨ Key Features

| Feature                 | Description                                                |
| ----------------------- | ---------------------------------------------------------- |
| 👤 Customer Management  | Register and manage customer information                   |
| 🏦 Savings Account      | Create savings accounts with configurable interest rates   |
| 💳 Current Account      | Create current accounts with overdraft facilities          |
| 💰 Deposit Money        | Deposit funds with automatic balance updates               |
| 💸 Withdraw Money       | Withdraw funds with balance and overdraft validation       |
| 🧾 Transaction Receipts | Generate unique transaction IDs and detailed receipts      |
| 📊 Loan Management      | Evaluate loan eligibility based on total account balance   |
| 🔍 Account Details      | Display account information using polymorphism             |
| ⚠️ Exception Handling   | Handle invalid accounts, customers, and insufficient funds |
| ⏰ Transaction Timestamp | Record the date and time of each transaction               |

## 🛠️ Technologies Used

- **Programming Language:** Java
- **JDK Version:** 17 or later
- **IDE:** Eclipse IDE
- **Concepts:** Object-Oriented Programming
- **Data Structures:** Java Collections Framework
- **Exception Handling:** Custom Java Exceptions
- **Build Tool:** Java Compiler (`javac`)

## 🧠 OOP Concepts Implemented

### 1. Encapsulation

All important attributes are declared private or protected. Controlled access is provided through constructors, getters, and domain methods.

### 2. Inheritance

The abstract `BankAccount` class is extended by:

- `SavingsAccount`
- `CurrentAccount`

Similarly, `Transaction` is extended by:

- `DepositTransaction`
- `WithdrawalTransaction`

### 3. Abstraction

Abstract classes define common structures and behaviors for bank accounts and transactions.

### 4. Polymorphism

Method overriding is implemented through:

- `displayAccountDetails()`
- `execute()`

The appropriate implementation is selected dynamically at runtime.

### 5. Association & Aggregation

- Bank accounts maintain references to customers.
- Transactions are associated with specific bank accounts.
- Loans are associated with customers.

## 📂 Project Structure

```text
Banking-Management-System---Java/
│
├── exception/
│   ├── AccountNotFoundException.java
│   ├── CustomerNotFoundException.java
│   └── InsufficientBalanceException.java
│
├── model/
│   ├── BankAccount.java
│   ├── SavingsAccount.java
│   ├── CurrentAccount.java
│   ├── Customer.java
│   ├── Transaction.java
│   ├── DepositTransaction.java
│   ├── WithdrawalTransaction.java
│   └── Loan.java
│
├── service/
│   └── BankingService.java
│
├── util/
│   └── ValidationUtil.java
│
├── main/
│   └── BankingManagementSystem.java
│
├── screenshots/
│   ├── figure1_menu.png
│   ├── figure2_add_customer.png
│   ├── figure3_open_accounts.png
│   ├── figure4_deposit_receipt.png
│   ├── figure5_withdraw_receipt.png
│   ├── figure6_loan_approval.png
│   ├── figure7_loan_rejection.png
│   ├── figure8_display_account.png
│   ├── figure9_exception_handling.png
│   └── figure10_exit.png
│
├── Java Assignment 2.docx
└── README.md
```

## ⚙️ Business Rules

**1. Account Creation**

- Savings accounts support an interest rate.
- Current accounts support an overdraft limit.

**2. Withdrawal Validation**

- Withdrawals must be positive.
- Savings accounts cannot exceed their available balance.
- Current accounts can use their configured overdraft limit.

**3. Transaction Management**

- Every transaction has a unique ID.
- Transactions are linked to a specific account.
- Each transaction records a timestamp.
- Account balances are updated immediately.

**4. Loan Eligibility**

A loan is approved only when:

```text
Loan Amount > 0

Loan Amount <= Total Customer Balance × 3
```

**5. Exception Handling**

- `AccountNotFoundException`
- `CustomerNotFoundException`
- `InsufficientBalanceException`

## 🚀 Getting Started

### Prerequisites

Make sure you have installed:

- Java JDK 17 or later
- Eclipse IDE (optional)
- Windows PowerShell / Command Prompt or Terminal

Verify your Java installation:

```bash
java -version
javac -version
```

### Method 1: Run Using Command Prompt / PowerShell

**Step 1: Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/Banking-Management-System---Java.git
```

**Step 2: Navigate to the project directory**

```bash
cd Banking-Management-System---Java
```

**Step 3: Compile the Java files**

```bash
javac -d bin exception/*.java util/*.java model/*.java service/*.java main/*.java
```

**Step 4: Execute the application**

```bash
java -cp bin main.BankingManagementSystem
```

### Method 2: Run Using Eclipse IDE

1. Open Eclipse IDE.
2. Select **File → Open Projects from File System**.
3. Select the project directory.
4. Click **Finish**.
5. Open `main/BankingManagementSystem.java`.
6. Right-click the file.
7. Select **Run As → Java Application**.
8. Interact with the application through the Eclipse Console.

## 🖥️ Application Menu

```text
=========================================
         BANKING MANAGEMENT SYSTEM
=========================================

1. Add Customer
2. Open Account
3. Deposit Money
4. Withdraw Money
5. Apply Loan
6. Display Account Details
7. Exit

Choose an option:
```

## 🧪 Sample Transaction Receipt

```text
=========================================
       TRANSACTION RECEIPT (DEPOSIT)
=========================================

Transaction ID : TXN1001
Transaction    : Deposit
Account Number : SB1001
Customer Name  : Pragadheeshwar D
Amount         : 2500.00
Timestamp      : 2026-12-01 10:30:45

-----------------------------------------
Previous Balance : 5000.00
Deposited Amount : 2500.00
New Balance      : 7500.00
-----------------------------------------

       TRANSACTION SUCCESSFUL
=========================================
```

*Illustrative sample output.*

## 📸 Application Screenshots

The following screenshots demonstrate the application's execution and functionality.

| Screenshot                       | Description                          |
| -------------------------------- | ------------------------------------ |
| `figure1_menu.png`               | Main application menu                |
| `figure2_add_customer.png`       | Customer registration                |
| `figure3_open_accounts.png`      | Savings and current account creation |
| `figure4_deposit_receipt.png`    | Deposit transaction receipt          |
| `figure5_withdraw_receipt.png`   | Withdrawal transaction receipt       |
| `figure6_loan_approval.png`      | Successful loan application          |
| `figure7_loan_rejection.png`     | Rejected loan application            |
| `figure8_display_account.png`    | Account details                      |
| `figure9_exception_handling.png` | Exception handling                   |
| `figure10_exit.png`              | Application exit                     |

## 🎯 Learning Outcomes

Through this project, the following concepts were practiced:

- Designing real-world applications using Java.
- Applying object-oriented programming principles.
- Implementing abstract classes and inheritance.
- Understanding runtime polymorphism.
- Managing relationships between Java objects.
- Creating and handling custom exceptions.
- Validating financial transactions.
- Organizing Java applications using packages.
- Building interactive console-based applications.

## 🔮 Future Enhancements

- Database integration using MySQL and JDBC.
- Secure customer login and authentication.
- Password-protected banking operations.
- Persistent transaction history.
- Monthly savings interest calculation.
- Loan repayment and EMI management.
- Graphical User Interface using Java Swing or JavaFX.

## 📄 Assignment Documentation

The complete assignment documentation, including source code, execution screenshots, and repository details, is available in:

**`Java Assignment 2.docx`**

## 👨‍💻 Author

\<p align="center">   \<b>PRAGADHEESHWAR D\</b>\<br/>   B.Tech – Information Technology\<br/>   Karpagam College of Engineering \</p>

\<p align="center">   \<a href="[https://github.com/pragadheeshwar-d](https://github.com/pragadheeshwar-d)">     \<img src="[https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Profile-black?style=for-the-badge\&logo=github)"/>   \</a>   \<a href="[https://linkedin.com/in/pragadheeshwar06](https://linkedin.com/in/pragadheeshwar06)">     \<img src="[https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge&logo=linkedin](https://img.shields.io/badge/LinkedIn-Connect-blue?style=for-the-badge\&logo=linkedin)"/>   \</a> \</p>

---

\<p align="center">
&#x20; ⭐ If you find this project useful, consider giving it a star!\<br/>
&#x20; \<b>Built with Java | Powered by OOP | Designed for Learning\</b>
\</p>
