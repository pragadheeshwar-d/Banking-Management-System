package model;

public class DepositTransaction extends Transaction {
    public DepositTransaction(String transactionId, BankAccount account, double amount) {
        super(transactionId, account, amount);
    }

    @Override
    public void execute() {
        account.deposit(amount);
        printReceipt();
    }

    public void printReceipt() {
        System.out.println("\n--- TRANSACTION RECEIPT (DEPOSIT) ---");
        System.out.println("Transaction ID: " + transactionId);
        System.out.println("Account Number: " + account.getAccountNumber());
        System.out.println("Deposited Amount: $" + amount);
        System.out.println("Updated Balance: $" + account.getBalance());
        System.out.println("Timestamp: " + timestamp);
        System.out.println("--------------------------------------\n");
    }
}
