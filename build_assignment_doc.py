import os
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def build_document(input_path, output_path):
    doc = docx.Document(input_path)
    
    # 1. Update Table 0 (Front Sheet)
    t0 = doc.tables[0]
    t0.rows[5].cells[1].text = '6. Banking Management System'
    t0.rows[6].cells[1].text = 'https://github.com/PRAGADHEESHWAR-D/BankingManagementSystem'
    
    # Format updated cells in Table 0
    for r_idx in [5, 6]:
        cell = t0.rows[r_idx].cells[1]
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(10)
    
    # 2. Update Table 2 (Rubrics Sheet)
    t2 = doc.tables[2]
    # Specification No. & Title is in row 1, col 5
    t2.rows[1].cells[5].text = '6. Banking Management System'
    # GitHub Link is in row 3, col 5
    t2.rows[3].cells[5].text = 'https://github.com/PRAGADHEESHWAR-D/BankingManagementSystem'
    
    for (r_idx, c_idx) in [(1, 5), (3, 5)]:
        cell = t2.rows[r_idx].cells[c_idx]
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.name = 'Calibri'
                run.font.size = Pt(9)
    
    # 3. Find Section 2 Heading: '2. Java Source Code'
    p35_idx = None
    for idx, p in enumerate(doc.paragraphs):
        if '2. Java Source Code' in p.text:
            p35_idx = idx
            break
            
    print(f'Found \"2. Java Source Code\" at paragraph index {p35_idx}')
    
    # Remove all paragraphs after P35
    total_to_remove = len(doc.paragraphs) - (p35_idx + 1)
    print(f'Removing {total_to_remove} old placeholder paragraphs after P{p35_idx}...')
    for _ in range(total_to_remove):
        p_to_del = doc.paragraphs[-1]
        p_to_del._element.getparent().remove(p_to_del._element)
        
    print(f'Paragraph count after removal: {len(doc.paragraphs)}')
    
    # 4. Append all 14 Java source code files
    java_files = [
        'exception/InsufficientBalanceException.java',
        'exception/AccountNotFoundException.java',
        'exception/CustomerNotFoundException.java',
        'util/ValidationUtil.java',
        'model/Customer.java',
        'model/BankAccount.java',
        'model/SavingsAccount.java',
        'model/CurrentAccount.java',
        'model/Transaction.java',
        'model/DepositTransaction.java',
        'model/WithdrawalTransaction.java',
        'model/Loan.java',
        'service/BankingService.java',
        'main/BankingManagementSystem.java'
    ]
    
    # Page break after heading '2. Java Source Code'
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    
    for file_rel in java_files:
        if not os.path.exists(file_rel):
            print(f'WARNING: {file_rel} not found!')
            continue
            
        with open(file_rel, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        # File path header
        p_hdr = doc.add_paragraph()
        p_hdr.paragraph_format.space_before = Pt(8)
        p_hdr.paragraph_format.space_after = Pt(2)
        p_hdr.paragraph_format.line_spacing = 1.0
        r_hdr = p_hdr.add_run(file_rel)
        r_hdr.font.name = 'Consolas'
        r_hdr.font.size = Pt(9.5)
        r_hdr.font.bold = True
        r_hdr.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
        
        # Code lines
        for line in lines:
            line_str = line.rstrip('\r\n')
            p_line = doc.add_paragraph()
            p_line.paragraph_format.space_before = Pt(1.5)
            p_line.paragraph_format.space_after = Pt(1.5)
            p_line.paragraph_format.line_spacing = 1.0
            
            # Preserve leading spaces
            r_line = p_line.add_run(line_str if line_str else '')
            r_line.font.name = 'Consolas'
            r_line.font.size = Pt(9.5)
            r_line.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
            
        # Small spacer between files
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(4)
        p_sp.paragraph_format.space_after = Pt(4)
        
    # 5. Section 3: Execution Output Screenshots
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    
    p_s3 = doc.add_paragraph()
    p_s3.paragraph_format.space_before = Pt(12)
    p_s3.paragraph_format.space_after = Pt(4)
    r_s3 = p_s3.add_run('3. Execution Output Screenshots')
    r_s3.font.name = 'Calibri'
    r_s3.font.size = Pt(11)
    r_s3.font.bold = True
    
    p_s3_sub = doc.add_paragraph()
    p_s3_sub.paragraph_format.space_before = Pt(0)
    p_s3_sub.paragraph_format.space_after = Pt(12)
    r_s3_sub = p_s3_sub.add_run('(Eclipse Console screenshots only – menu display, a validation / error-handling example, and every Expected Output item in your specification, each with a one-line caption)')
    r_s3_sub.font.name = 'Calibri'
    r_s3_sub.font.size = Pt(9.5)
    r_s3_sub.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    
    figures = [
        ('screenshots/figure1_menu.png', 'Figure 1: Main menu display of the Banking Management System.'),
        ('screenshots/figure2_add_customer.png', 'Figure 2: Customer registration with personal identification details.'),
        ('screenshots/figure3_open_accounts.png', 'Figure 3: Opening Savings Account and Current Account with overdraft limit.'),
        ('screenshots/figure4_deposit_receipt.png', 'Figure 4: Deposit transaction receipt and immediate account balance update.'),
        ('screenshots/figure5_withdraw_receipt.png', 'Figure 5: Withdrawal transaction receipt displaying updated balance after verification.'),
        ('screenshots/figure6_loan_approval.png', 'Figure 6: Loan approval output when requested amount meets eligibility criteria.'),
        ('screenshots/figure7_loan_rejection.png', 'Figure 7: Loan rejection output when requested amount exceeds eligibility limit.'),
        ('screenshots/figure8_display_account.png', 'Figure 8: Displaying detailed account information for Savings and Current accounts.'),
        ('screenshots/figure9_exception_handling.png', 'Figure 9: Input validation and exception handling for insufficient balance and invalid account/choice.'),
        ('screenshots/figure10_exit.png', 'Figure 10: Graceful termination of the Banking Management System application.')
    ]
    
    for img_path, caption in figures:
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(2)
        r_img = p_img.add_run()
        r_img.add_picture(img_path, width=Inches(5.7))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(12)
        r_cap = p_cap.add_run(caption)
        r_cap.font.name = 'Calibri'
        r_cap.font.size = Pt(9.5)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        
    # 6. Section 4: GitHub Repository Link
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    
    p_s4 = doc.add_paragraph()
    p_s4.paragraph_format.space_before = Pt(12)
    p_s4.paragraph_format.space_after = Pt(4)
    r_s4 = p_s4.add_run('4. GitHub Repository Link')
    r_s4.font.name = 'Calibri'
    r_s4.font.size = Pt(11)
    r_s4.font.bold = True
    
    p_s4_sub = doc.add_paragraph()
    p_s4_sub.paragraph_format.space_before = Pt(0)
    p_s4_sub.paragraph_format.space_after = Pt(10)
    r_s4_sub = p_s4_sub.add_run('(Paste the repository URL. README.md must contain the problem statement, how to compile/run, and your name & roll no.)')
    r_s4_sub.font.name = 'Calibri'
    r_s4_sub.font.size = Pt(9.5)
    r_s4_sub.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    
    p_url = doc.add_paragraph()
    p_url.paragraph_format.space_before = Pt(6)
    p_url.paragraph_format.space_after = Pt(10)
    r_u1 = p_url.add_run('GitHub Repository URL: ')
    r_u1.font.name = 'Calibri'
    r_u1.font.size = Pt(10)
    r_u1.font.bold = True
    
    r_u2 = p_url.add_run('https://github.com/PRAGADHEESHWAR-D/BankingManagementSystem')
    r_u2.font.name = 'Calibri'
    r_u2.font.size = Pt(10)
    r_u2.font.color.rgb = RGBColor(0x05, 0x63, 0xC1)
    r_u2.font.underline = True
    
    # Summary of Repository & README Documentation
    p_doc_title = doc.add_paragraph()
    p_doc_title.paragraph_format.space_before = Pt(8)
    p_doc_title.paragraph_format.space_after = Pt(4)
    r_dt = p_doc_title.add_run('README.md & Repository Documentation Summary:')
    r_dt.font.name = 'Calibri'
    r_dt.font.size = Pt(10.5)
    r_dt.font.bold = True
    
    doc_points = [
        ('Project Title', 'Banking Management System (Specification No. 6)'),
        ('Student Name', 'PRAGADHEESHWAR D'),
        ('Register Number', '717825F140'),
        ('Course & Department', '23CSR306 Java Programming | II Year / IT / Semester III / Section A'),
        ('Package Architecture', 'main, model, service, exception, util (14 Java Source Files)'),
        ('OOP Principles Implemented', 'Encapsulation (private fields & getters), Inheritance (BankAccount -> SavingsAccount, CurrentAccount; Transaction -> DepositTransaction, WithdrawalTransaction), Aggregation (Customer in BankAccount, BankAccount in Transaction, Customer in Loan), Polymorphism (abstract execute() and displayAccountDetails() overrides)'),
        ('Business Rules Enforced', 'Rule 1: Savings and Current account support with overdraft limit; Rule 2: Balance & overdraft verification prior to withdrawals; Rule 3: Immediate balance updates on deposit/withdrawal; Rule 4: Loan eligibility evaluated against 3x total account balance; Rule 5: All transactions linked to specific accounts with receipt generation.'),
        ('Compilation & Run Command', 'javac -d bin exception/*.java util/*.java model/*.java service/*.java main/*.java\njava -cp bin main.BankingManagementSystem')
    ]
    
    for label, val in doc_points:
        p_pt = doc.add_paragraph()
        p_pt.paragraph_format.space_before = Pt(2)
        p_pt.paragraph_format.space_after = Pt(2)
        p_pt.paragraph_format.left_indent = Inches(0.25)
        
        r_lbl = p_pt.add_run(f'• {label}: ')
        r_lbl.font.name = 'Calibri'
        r_lbl.font.size = Pt(9.5)
        r_lbl.font.bold = True
        
        r_val = p_pt.add_run(val)
        r_val.font.name = 'Calibri'
        r_val.font.size = Pt(9.5)
        r_val.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        
    doc.save(output_path)
    print(f'Document saved successfully to {output_path}')

if __name__ == '__main__':
    build_document('Java Assignment 2.docx', 'Java Assignment 2_updated.docx')
