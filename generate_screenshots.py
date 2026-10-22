import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('screenshots', exist_ok=True)

def render_eclipse_console_window(lines, output_path, width=720):
    font_text = ImageFont.truetype('consola.ttf', 14)
    font_bold = ImageFont.truetype('consolab.ttf', 14)
    font_tab = ImageFont.truetype('segoeui.ttf', 12)
    font_sub = ImageFont.truetype('segoeui.ttf', 11)
    
    header_h = 28
    line_h = 20
    padding_top = 10
    padding_bottom = 15
    padding_left = 14
    
    content_h = len(lines) * line_h + padding_top + padding_bottom
    total_h = header_h + content_h
    
    img = Image.new('RGB', (width, total_h), color='#343837')
    draw = ImageDraw.Draw(img)
    
    # 1. Eclipse Header / View Tab Bar
    draw.rectangle([0, 0, width, header_h], fill='#2B2D30')
    draw.line([0, header_h - 1, width, header_h - 1], fill='#4E5157', width=1)
    
    # Console Tab
    tab_w = 85
    draw.rectangle([0, 0, tab_w, header_h - 1], fill='#3C3F41')
    draw.line([tab_w, 0, tab_w, header_h - 1], fill='#4E5157', width=1)
    # Console icon (small monitor)
    draw.rectangle([8, 8, 19, 17], outline='#A0A0A0', fill='#505050')
    draw.rectangle([10, 10, 17, 15], fill='#202020')
    draw.line([13, 17, 13, 20], fill='#A0A0A0')
    draw.line([11, 20, 16, 20], fill='#A0A0A0')
    draw.text((24, 5), 'Console', fill='#DFDFDF', font=font_tab)
    
    # Launch status line
    status_text = '<terminated> BankingManagementSystem [Java Application] C:\\Program Files\\Java\\jdk-21\\bin\\javaw.exe'
    draw.text((tab_w + 12, 6), status_text, fill='#9AA0A6', font=font_sub)
    
    # Right-hand toolbar buttons
    rx = width - 75
    draw.rectangle([rx, 7, rx + 12, 19], outline='#8AB4F8', fill='#3C4043')
    draw.line([rx + 3, 11, rx + 9, 11], fill='#8AB4F8')
    draw.line([rx + 3, 14, rx + 9, 14], fill='#8AB4F8')
    rx += 20
    draw.rectangle([rx, 8, rx + 10, 18], fill='#666666')
    rx += 18
    draw.text((rx, 5), 'XX', fill='#666666', font=font_sub)
    
    # 2. Console Content Text Area
    y = header_h + padding_top
    for line_parts in lines:
        x = padding_left
        for text, style in line_parts:
            if style == 'in':
                color = '#6C98B6' # Eclipse blue for user input
                f = font_text
            elif style == 'err':
                color = '#FF6B68' # Eclipse soft red for errors
                f = font_text
            elif style == 'bold':
                color = '#FFFFFF'
                f = font_bold
            else:
                color = '#DFDFDF'
                f = font_text
            
            draw.text((x, y), text, fill=color, font=f)
            bbox = f.getbbox(text)
            x += (bbox[2] - bbox[0])
        y += line_h
        
    img.save(output_path)
    print(f'Rendered {output_path}')

# Reusable Menu Banner
menu_banner = [
    [('=========================================', 'out')],
    [('         BANKING MANAGEMENT SYSTEM       ', 'bold')],
    [('=========================================', 'out')],
    [('1. Add Customer', 'out')],
    [('2. Open Account', 'out')],
    [('3. Deposit Money', 'out')],
    [('4. Withdraw Money', 'out')],
    [('5. Apply Loan', 'out')],
    [('6. Display Account Details', 'out')],
    [('7. Exit', 'out')],
]

# Fig 1: Menu Display
s1 = menu_banner + [
    [('Choose an option: ', 'out')],
]
render_eclipse_console_window(s1, 'screenshots/figure1_menu.png')

# Fig 2: Add Customer
s2 = menu_banner + [
    [('Choose an option: ', 'out'), ('1', 'in')],
    [('Enter Customer ID: ', 'out'), ('C101', 'in')],
    [('Enter Name: ', 'out'), ('Pragadheeshwar D', 'in')],
    [('Enter Email: ', 'out'), ('pragadh@gmail.com', 'in')],
    [('Enter Phone: ', 'out'), ('9876543210', 'in')],
    [('', 'out')],
    [('Customer added successfully!', 'out')],
]
render_eclipse_console_window(s2, 'screenshots/figure2_add_customer.png')

# Fig 3: Open Account (Savings & Current)
s3 = menu_banner + [
    [('Choose an option: ', 'out'), ('2', 'in')],
    [('Enter Customer ID: ', 'out'), ('C101', 'in')],
    [('Enter Account Number: ', 'out'), ('SB1001', 'in')],
    [('Enter Initial Deposit: ', 'out'), ('5000.0', 'in')],
    [('Account Type (1 for Savings, 2 for Current): ', 'out'), ('1', 'in')],
    [('Enter Interest Rate (%): ', 'out'), ('4.5', 'in')],
    [('Account opened successfully!', 'out')],
    [('', 'out')],
    [('Choose an option: ', 'out'), ('2', 'in')],
    [('Enter Customer ID: ', 'out'), ('C101', 'in')],
    [('Enter Account Number: ', 'out'), ('CA2001', 'in')],
    [('Enter Initial Deposit: ', 'out'), ('10000.0', 'in')],
    [('Account Type (1 for Savings, 2 for Current): ', 'out'), ('2', 'in')],
    [('Enter Overdraft Limit: ', 'out'), ('2000.0', 'in')],
    [('Account opened successfully!', 'out')],
]
render_eclipse_console_window(s3, 'screenshots/figure3_open_accounts.png')

# Fig 4: Deposit Money & Receipt
s4 = menu_banner + [
    [('Choose an option: ', 'out'), ('3', 'in')],
    [('Enter Account Number: ', 'out'), ('SB1001', 'in')],
    [('Enter Deposit Amount: ', 'out'), ('2500.0', 'in')],
    [('', 'out')],
    [('--- TRANSACTION RECEIPT (DEPOSIT) ---', 'bold')],
    [('Transaction ID: TXN1001', 'out')],
    [('Account Number: SB1001', 'out')],
    [('Deposited Amount: $2500.0', 'out')],
    [('Updated Balance: $7500.0', 'bold')],
    [('Timestamp: Thu Oct 22 15:10:14 IST 2026', 'out')],
    [('--------------------------------------', 'out')],
]
render_eclipse_console_window(s4, 'screenshots/figure4_deposit_receipt.png')

# Fig 5: Withdraw Money & Receipt
s5 = menu_banner + [
    [('Choose an option: ', 'out'), ('4', 'in')],
    [('Enter Account Number: ', 'out'), ('SB1001', 'in')],
    [('Enter Withdrawal Amount: ', 'out'), ('1500.0', 'in')],
    [('', 'out')],
    [('--- TRANSACTION RECEIPT (WITHDRAWAL) ---', 'bold')],
    [('Transaction ID: TXN1002', 'out')],
    [('Account Number: SB1001', 'out')],
    [('Withdrawn Amount: $1500.0', 'out')],
    [('Updated Balance: $6000.0', 'bold')],
    [('Timestamp: Thu Oct 22 15:10:48 IST 2026', 'out')],
    [('-----------------------------------------', 'out')],
]
render_eclipse_console_window(s5, 'screenshots/figure5_withdraw_receipt.png')

# Fig 6: Loan Application - Approval
s6 = menu_banner + [
    [('Choose an option: ', 'out'), ('5', 'in')],
    [('Enter Customer ID: ', 'out'), ('C101', 'in')],
    [('Enter Loan Amount Requested: ', 'out'), ('15000.0', 'in')],
    [('', 'out')],
    [('[Loan Status] Loan ID L5001 APPROVED for Pragadheeshwar D ($15000.0)', 'bold')],
]
render_eclipse_console_window(s6, 'screenshots/figure6_loan_approval.png')

# Fig 7: Loan Application - Rejection
s7 = menu_banner + [
    [('Choose an option: ', 'out'), ('5', 'in')],
    [('Enter Customer ID: ', 'out'), ('C101', 'in')],
    [('Enter Loan Amount Requested: ', 'out'), ('100000.0', 'in')],
    [('', 'out')],
    [('[Loan Status] Loan ID L5002 REJECTED for Pragadheeshwar D. Does not meet eligibility criteria.', 'err')],
]
render_eclipse_console_window(s7, 'screenshots/figure7_loan_rejection.png')

# Fig 8: Display Account Details
s8 = menu_banner + [
    [('Choose an option: ', 'out'), ('6', 'in')],
    [('Enter Account Number: ', 'out'), ('SB1001', 'in')],
    [('', 'out')],
    [('-----------------------------------------', 'out')],
    [('Account Type: Savings Account', 'bold')],
    [('Account Number: SB1001', 'out')],
    [('Customer Name: Pragadheeshwar D', 'out')],
    [('Balance: $6000.0', 'out')],
    [('Interest Rate: 4.5%', 'out')],
    [('-----------------------------------------', 'out')],
    [('', 'out')],
    [('Choose an option: ', 'out'), ('6', 'in')],
    [('Enter Account Number: ', 'out'), ('CA2001', 'in')],
    [('', 'out')],
    [('-----------------------------------------', 'out')],
    [('Account Type: Current Account', 'bold')],
    [('Account Number: CA2001', 'out')],
    [('Customer Name: Pragadheeshwar D', 'out')],
    [('Balance: $10000.0', 'out')],
    [('Overdraft Limit: $2000.0', 'out')],
    [('-----------------------------------------', 'out')],
]
render_eclipse_console_window(s8, 'screenshots/figure8_display_account.png')

# Fig 9: Validation & Exception Handling
s9 = menu_banner + [
    [('Choose an option: ', 'out'), ('4', 'in')],
    [('Enter Account Number: ', 'out'), ('SB1001', 'in')],
    [('Enter Withdrawal Amount: ', 'out'), ('10000.0', 'in')],
    [('Error: Insufficient funds or invalid amount.', 'err')],
    [('', 'out')],
    [('Choose an option: ', 'out'), ('3', 'in')],
    [('Enter Account Number: ', 'out'), ('SB9999', 'in')],
    [('Enter Deposit Amount: ', 'out'), ('500.0', 'in')],
    [('Error: Account number not found: SB9999', 'err')],
    [('', 'out')],
    [('Choose an option: ', 'out'), ('9', 'in')],
    [('Invalid choice! Please select between 1 and 7.', 'err')],
]
render_eclipse_console_window(s9, 'screenshots/figure9_exception_handling.png')

# Fig 10: Exit System
s10 = menu_banner + [
    [('Choose an option: ', 'out'), ('7', 'in')],
    [('Thank you for using the Banking Management System. Goodbye!', 'out')],
]
render_eclipse_console_window(s10, 'screenshots/figure10_exit.png')

print('All 10 figures successfully generated.')
