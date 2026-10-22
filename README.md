# Banking-Management-System---Java
**Specification 6 — Banking Management System (Java OOP Mini-Project)**

---

## Student Information
- **Name of the Student:** PRAGADHEESHWAR D
- **Register Number:** 717825F140
- **Course Code & Title:** 23CSR306 – JAVA PROGRAMMING
- **Year / Department / Semester / Section:** II / IT / III / A
- **Assignment:** II – OOP Mini Project
- **Specification No. & Title:** 6. Banking Management System

---

## 1. Problem Statement
Design and implement a Java console application for a **Banking Management System** that manages customers, accounts, deposits, withdrawals, and loans. The application provides an interactive menu-driven interface enabling customers to create savings and current accounts, deposit and withdraw funds with immediate balance updates and transaction receipts, apply for loans subject to eligibility verification, and inspect account details.

---

## 2. Business Rules Enforced
1. **Account Types:** Customers can open **Savings Accounts** (with interest rate) or **Current Accounts** (with overdraft limit).
2. **Withdrawal Verification:** Account balance (including overdraft limit for current accounts) must be validated before allowing any withdrawal.
3. **Immediate Balance Updates:** All financial transactions (deposit and withdrawal) immediately update the corresponding account balance.
4. **Loan Eligibility:** Loans can only be approved if eligibility criteria are met — the requested loan amount must be positive and not exceed **3 times the customer's total balance across all accounts**.
5. **Account-Linked Transactions:** Every transaction is linked to a specific bank account, tracked with a unique transaction ID (`TXN1001`, `TXN1002`, ...), timestamped, and outputs an itemized transaction receipt.

---

## 3. Object-Oriented Programming (OOP) Architecture

The application is architected adhering to standard OOP design principles:

### A. Encapsulation
- All entity attributes (e.g., `customerId`, `name`, `balance`, `interestRate`, `overdraftLimit`) are declared `private` or `protected`.
- Controlled access is provided through public getters, constructor initialization, and domain methods (`deposit()`, `withdraw()`, `evaluateLoan()`).

### B. Inheritance
- `BankAccount` serves as the abstract base class, inherited by specialized derived classes `SavingsAccount` and `CurrentAccount`.
- `Transaction` serves as the abstract base class, inherited by `DepositTransaction` and `WithdrawalTransaction`.

### C. Aggregation & Association
- `BankAccount` holds an aggregation relationship with `Customer` (`protected Customer customer`).
- `Transaction` maintains a reference to `BankAccount` (`protected BankAccount account`).
- `Loan` associates with `Customer` (`private Customer customer`).

### D. Polymorphism
- **Dynamic Method Dispatch:** Abstract method `displayAccountDetails()` declared in `BankAccount` is overridden in `SavingsAccount` (showing interest rate) and `CurrentAccount` (showing overdraft limit).
- Abstract method `execute()` declared in `Transaction` is overridden polymorphically in `DepositTransaction` and `WithdrawalTransaction`.

---

## 4. Package & Project Structure

```
BankingManagementSystem/
│
├── exception/
│   ├── AccountNotFoundException.java     # Custom unchecked exception for missing accounts
│   ├── CustomerNotFoundException.java    # Custom unchecked exception for missing customers
│   └── InsufficientBalanceException.java  # Custom exception for insufficient funds/overdraft
│
├── model/
│   ├── BankAccount.java                  # Abstract base class for accounts
│   ├── SavingsAccount.java               # Savings account with interest rate
│   ├── CurrentAccount.java               # Current account with overdraft limit
│   ├── Customer.java                     # Customer entity model
│   ├── Transaction.java                  # Abstract base transaction class
│   ├── DepositTransaction.java           # Concrete deposit execution & receipt
│   ├── WithdrawalTransaction.java        # Concrete withdrawal execution & receipt
│   └── Loan.java                         # Loan model & eligibility evaluator
│
├── service/
│   └── BankingService.java               # Business logic & repository coordinator
│
├── util/
│   └── ValidationUtil.java               # Static utility methods for input validation
│
├── main/
│   └── BankingManagementSystem.java      # Application entry point with console menu loop
│
├── screenshots/                          # Eclipse Console execution output screenshots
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
├── Java Assignment 2.docx               # Completed assignment submission document
└── README.md                             # Project documentation and run guide
```

---

## 5. How to Compile and Run

### Prerequisites
- Java Development Kit (JDK 17 or later; tested on OpenJDK 21)
- Windows PowerShell, Command Prompt, or Linux/macOS Terminal
- Alternatively: Eclipse IDE for Java Developers

### Method 1: Using Command Line (Terminal / PowerShell)

1. Open PowerShell or Terminal and navigate to the project root directory:
   ```powershell
   cd "c:\Users\praga\OneDrive\Documents\JAVA ASSIGNMENT"
   ```

2. Compile all Java packages into the `bin` directory:
   ```powershell
   javac -d bin exception/*.java util/*.java model/*.java service/*.java main/*.java
   ```

3. Run the application:
   ```powershell
   java -cp bin main.BankingManagementSystem
   ```

### Method 2: Running in Eclipse IDE

1. Launch **Eclipse IDE**.
2. Select **File > Open Projects from File System...**
3. Set the directory to this project folder and click **Finish**.
4. In the Package Explorer, navigate to `src/main/BankingManagementSystem.java` or `main/BankingManagementSystem.java`.
5. Right-click `BankingManagementSystem.java` > **Run As > Java Application**.
6. Interact with the application directly within the **Eclipse Console** tab.

---

## 6. Menu Options & Interactive Flow

The application presents the following menu:
```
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

### Sample Interactive Session

1. **Add Customer (Option 1):**
   - Customer ID: `C101`
   - Name: `Pragadheeshwar D`
   - Email: `pragadh@gmail.com`
   - Phone: `9876543210`

2. **Open Savings Account (Option 2):**
   - Customer ID: `C101`
   - Account Number: `SB1001`
   - Initial Deposit: `5000.0`
   - Type: `1` (Savings)
   - Interest Rate: `4.5%`

3. **Open Current Account (Option 2):**
   - Customer ID: `C101`
   - Account Number: `CA2001`
   - Initial Deposit: `10000.0`
   - Type: `2` (Current)
   - Overdraft Limit: `2000.0`

4. **Deposit Money (Option 3):**
   - Account Number: `SB1001`, Amount: `2500.0`
   - Prints `TRANSACTION RECEIPT (DEPOSIT)` with Transaction ID `TXN1001`, new balance `$7500.0`.

5. **Withdraw Money (Option 4):**
   - Account Number: `SB1001`, Amount: `1500.0`
   - Prints `TRANSACTION RECEIPT (WITHDRAWAL)` with Transaction ID `TXN1002`, new balance `$6000.0`.

6. **Apply Loan (Option 5):**
   - Customer ID: `C101`, Loan Amount: `15000.0`
   - Result: `APPROVED` (Total balance across accounts is `$16000.0`; limit is 3x = `$48000.0`).
   - Customer ID: `C101`, Loan Amount: `100000.0`
   - Result: `REJECTED` (Exceeds 3x balance limit).

7. **Display Account Details (Option 6):**
   - Shows polymorphic details for both `SB1001` (Savings) and `CA2001` (Current).

8. **Exception Handling:**
   - Withdrawing `$10000.0` from `SB1001`: Triggers `InsufficientBalanceException`.
   - Accessing non-existent account `SB9999`: Triggers `AccountNotFoundException`.
   - Invalid menu choice `9`: Handles format gracefully without application termination.

---

## 7. Submission Checklist & Status
- [x] All 8 required classes implemented (`BankAccount`, `SavingsAccount`, `CurrentAccount`, `Customer`, `Transaction`, `DepositTransaction`, `WithdrawalTransaction`, `Loan`).
- [x] Business Rules 1 to 5 fully enforced.
- [x] Custom exceptions and input validation implemented.
- [x] All menu options functional with proper error handling.
- [x] Transaction receipts and updated balances displayed.
- [x] Loan eligibility approval and rejection working.
- [x] Eclipse Console screenshots captured with captions.
- [x] Word Document (`Java Assignment 2.docx`) formatted with student front sheet, source code, screenshots, and repository links.
