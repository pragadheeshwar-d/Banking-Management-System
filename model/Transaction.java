package model;

import java.util.Date;

public abstract class Transaction {
    protected String transactionId;
    protected BankAccount account;
    protected double amount;
    protected Date timestamp;

    public Transaction(String transactionId, BankAccount account, double amount) {
        this.transactionId = transactionId;
        this.account = account;
        this.amount = amount;
        this.timestamp = new Date();
    }

    public abstract void execute();
}
