package model;

public class CurrentAccount extends BankAccount {
    private double overdraftLimit;

    public CurrentAccount(String accountNumber, Customer customer, double initialBalance, double overdraftLimit) {
        super(accountNumber, customer, initialBalance);
        this.overdraftLimit = overdraftLimit;
    }

    @Override
    public void withdraw(double amount) {
        if (util.ValidationUtil.isPositive(amount) && (balance + overdraftLimit) >= amount) {
            balance -= amount;
        } else {
            throw new exception.InsufficientBalanceException("Withdrawal exceeds balance and overdraft limit.");
        }
    }

    @Override
    public void displayAccountDetails() {
        System.out.println("Account Type: Current Account");
        System.out.println("Account Number: " + accountNumber);
        System.out.println("Customer Name: " + customer.getName());
        System.out.println("Balance: $" + balance);
        System.out.println("Overdraft Limit: $" + overdraftLimit);
    }
}
