package model;

public abstract class BankAccount {
    protected String accountNumber;
    protected Customer customer;
    protected double balance;

    public BankAccount(String accountNumber, Customer customer, double initialBalance) {
        this.accountNumber = accountNumber;
        this.customer = customer;
        this.balance = initialBalance;
    }

    public String getAccountNumber() { return accountNumber; }
    public Customer getCustomer() { return customer; }
    public double getBalance() { return balance; }

    public void deposit(double amount) {
        if (util.ValidationUtil.isPositive(amount)) {
            balance += amount;
        } else {
            throw new IllegalArgumentException("Deposit amount must be positive.");
        }
    }

    public void withdraw(double amount) {
        if (util.ValidationUtil.isPositive(amount) && amount <= balance) {
            balance -= amount;
        } else {
            throw new exception.InsufficientBalanceException("Insufficient funds or invalid amount.");
        }
    }

    public abstract void displayAccountDetails();
}
