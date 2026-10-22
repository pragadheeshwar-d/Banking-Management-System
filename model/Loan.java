package model;

public class Loan {
    private String loanId;
    private Customer customer;
    private double loanAmount;
    private boolean isApproved;

    public Loan(String loanId, Customer customer, double loanAmount) {
        this.loanId = loanId;
        this.customer = customer;
        this.loanAmount = loanAmount;
        this.isApproved = false;
    }

    public void evaluateLoan(double totalAccountBalance) {
        if (loanAmount <= (totalAccountBalance * 3) && loanAmount > 0) {
            isApproved = true;
            System.out.println("\n[Loan Status] Loan ID " + loanId + " APPROVED for " + customer.getName() + " ($" + loanAmount + ")");
        } else {
            isApproved = false;
            System.out.println("\n[Loan Status] Loan ID " + loanId + " REJECTED for " + customer.getName() + ". Does not meet eligibility criteria.");
        }
    }
}
