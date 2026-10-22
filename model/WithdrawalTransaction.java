package model;

public class WithdrawalTransaction extends Transaction {
    public WithdrawalTransaction(String transactionId, BankAccount account, double amount) {
        super(transactionId, account, amount);
    }

    @Override
    public void execute() {
        account.withdraw(amount);
        printReceipt();
    }

    public void printReceipt() {
        System.out.println("\n--- TRANSACTION RECEIPT (WITHDRAWAL) ---");
        System.out.println("Transaction ID: " + transactionId);
        System.out.println("Account Number: " + account.getAccountNumber());
        System.out.println("Withdrawn Amount: $" + amount);
        System.out.println("Updated Balance: $" + account.getBalance());
        System.out.println("Timestamp: " + timestamp);
        System.out.println("-----------------------------------------\n");
    }
}
