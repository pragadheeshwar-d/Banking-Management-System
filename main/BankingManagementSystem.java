package main;

import service.BankingService;
import java.util.Scanner;

public class BankingManagementSystem {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        BankingService service = new BankingService();

        while (true) {
            System.out.println("=========================================");
            System.out.println("         BANKING MANAGEMENT SYSTEM       ");
            System.out.println("=========================================");
            System.out.println("1. Add Customer");
            System.out.println("2. Open Account");
            System.out.println("3. Deposit Money");
            System.out.println("4. Withdraw Money");
            System.out.println("5. Apply Loan");
            System.out.println("6. Display Account Details");
            System.out.println("7. Exit");
            System.out.print("Choose an option: ");

            int choice;
            try {
                choice = Integer.parseInt(scanner.nextLine());
            } catch (NumberFormatException e) {
                System.out.println("Invalid input! Please enter a number between 1 and 7.\n");
                continue;
            }

            try {
                switch (choice) {
                    case 1:
                        System.out.print("Enter Customer ID: ");
                        String cid = scanner.nextLine();
                        System.out.print("Enter Name: ");
                        String name = scanner.nextLine();
                        System.out.print("Enter Email: ");
                        String email = scanner.nextLine();
                        System.out.print("Enter Phone: ");
                        String phone = scanner.nextLine();
                        service.addCustomer(cid, name, email, phone);
                        System.out.println();
                        System.out.println("Customer added successfully!\n");
                        break;

                    case 2:
                        System.out.print("Enter Customer ID: ");
                        String custId = scanner.nextLine();
                        System.out.print("Enter Account Number: ");
                        String accNum = scanner.nextLine();
                        System.out.print("Enter Initial Deposit: ");
                        double initBal = Double.parseDouble(scanner.nextLine());
                        System.out.print("Account Type (1 for Savings, 2 for Current): ");
                        int type = Integer.parseInt(scanner.nextLine());

                        if (type == 1) {
                            System.out.print("Enter Interest Rate (%): ");
                            double rate = Double.parseDouble(scanner.nextLine());
                            service.openSavingsAccount(accNum, custId, initBal, rate);
                        } else {
                            System.out.print("Enter Overdraft Limit: ");
                            double overdraft = Double.parseDouble(scanner.nextLine());
                            service.openCurrentAccount(accNum, custId, initBal, overdraft);
                        }
                        System.out.println("Account opened successfully!\n");
                        break;

                    case 3:
                        System.out.print("Enter Account Number: ");
                        String a_no = scanner.nextLine();
                        System.out.print("Enter Deposit Amount: ");
                        double depAmount = Double.parseDouble(scanner.nextLine());
                        service.deposit(a_no, depAmount);
                        break;

                    case 4:
                        System.out.print("Enter Account Number: ");
                        String acc_no = scanner.nextLine();
                        System.out.print("Enter Withdrawal Amount: ");
                        double witAmount = Double.parseDouble(scanner.nextLine());
                        service.withdraw(acc_no, witAmount);
                        break;

                    case 5:
                        System.out.print("Enter Customer ID: ");
                        String cust_id = scanner.nextLine();
                        System.out.print("Enter Loan Amount Requested: ");
                        double loanAmt = Double.parseDouble(scanner.nextLine());
                        service.applyLoan(cust_id, loanAmt);
                        break;

                    case 6:
                        System.out.print("Enter Account Number: ");
                        String dispAcc = scanner.nextLine();
                        service.displayAccount(dispAcc);
                        break;

                    case 7:
                        System.out.println("Thank you for using the Banking Management System. Goodbye!");
                        scanner.close();
                        System.exit(0);
                        break;

                    default:
                        System.out.println("Invalid choice! Please select between 1 and 7.\n");
                }
            } catch (Exception e) {
                System.out.println("Error: " + e.getMessage() + "\n");
            }
        }
    }
}
