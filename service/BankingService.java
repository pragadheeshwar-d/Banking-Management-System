package service;

import model.*;
import exception.*;
import java.util.*;

public class BankingService {
    private Map<String, Customer> customers = new HashMap<>();
    private Map<String, BankAccount> accounts = new HashMap<>();
    private int txnCounter = 1000;
    private int loanCounter = 5000;

    public void addCustomer(String id, String name, String email, String phone) {
        customers.put(id, new Customer(id, name, email, phone));
    }

    public Customer getCustomer(String id) {
        Customer c = customers.get(id);
        if (c == null) throw new CustomerNotFoundException("Customer ID not found: " + id);
        return c;
    }

    public void openSavingsAccount(String accNum, String custId, double initialBal, double rate) {
        Customer c = getCustomer(custId);
        accounts.put(accNum, new SavingsAccount(accNum, c, initialBal, rate));
    }

    public void openCurrentAccount(String accNum, String custId, double initialBal, double overdraft) {
        Customer c = getCustomer(custId);
        accounts.put(accNum, new CurrentAccount(accNum, c, initialBal, overdraft));
    }

    public BankAccount getAccount(String accNum) {
        BankAccount acc = accounts.get(accNum);
        if (acc == null) throw new AccountNotFoundException("Account number not found: " + accNum);
        return acc;
    }

    public void deposit(String accNum, double amount) {
        BankAccount acc = getAccount(accNum);
        Transaction tx = new DepositTransaction("TXN" + (++txnCounter), acc, amount);
        tx.execute();
    }

    public void withdraw(String accNum, double amount) {
        BankAccount acc = getAccount(accNum);
        Transaction tx = new WithdrawalTransaction("TXN" + (++txnCounter), acc, amount);
        tx.execute();
    }

    public void applyLoan(String custId, double loanAmt) {
        Customer c = getCustomer(custId);
        double totalBalance = 0;
        for (BankAccount acc : accounts.values()) {
            if (acc.getCustomer().getCustomerId().equals(custId)) {
                totalBalance += acc.getBalance();
            }
        }
        Loan loan = new Loan("L" + (++loanCounter), c, loanAmt);
        loan.evaluateLoan(totalBalance);
    }

    public void displayAccount(String accNum) {
        BankAccount acc = getAccount(accNum);
        System.out.println("\n-----------------------------------------");
        acc.displayAccountDetails();
        System.out.println("-----------------------------------------\n");
    }
}
