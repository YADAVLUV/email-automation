import pandas as pd
import smtplib
import time
import ssl
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

# --- Configuration Section ---
# 1. Your Email Credentials
# IMPORTANT: DO NOT use your regular password. You MUST use a Gmail App Password.
# See the instructions below on how to generate one.
sender_email = "yadavlove909@gmail.com "
app_password = "ieyj drcf nbrl lehj"  # Replace with your actual 16-digit App Password

# 2. Your Data
# Make sure your Excel file is in the same directory as this script, or provide the full path.
# The sheet must have columns titled 'Name', 'CompanyName', and 'Email'.
excel_file = "candidates.xlsx"
resume_file = "LOVEYADAVCV.pdf"  # IMPORTANT: Make sure to name your PDF resume file here

# 3. Email Content
# New email body template from user request, using f-string formatting
email_body_template = """\
Dear {name},

I am Love Yadav, a B.Tech fresher in Computer Science and Engineering (2025) from VIT Vellore, and I am desperately looking for an internship or job opportunity at your esteemed organization, {company_name}, to start my professional journey.

I am proficient in **C++, Python, JavaScript, Node.js, SQL, DBMS, HTML/CSS, and AI/ML**, with a solid foundation in **DSA, Operating Systems, and Computer Networks**. Along with my technical skills, I bring adaptability, problem-solving, perseverance, and teamwork as my strengths.

I would be truly grateful if you could kindly consider me for any fresher role or internship. Please find my resume attached for your reference.

Best regards,  
Love Yadav  
Phone: +91-9068147345  
Email: yadavlove909@gmail.com  
"""
subject_template = "Application for Software Engineer Role | Love Yadav | VIT Graduate 2025"

# --- Script Logic ---
def send_personalized_email(name, company_name, receiver_email):
    """
    Sends a single, personalized email to a recipient.
    """
    try:
        # Create a multipart message to include the attachment
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject_template

        # Attach the plain text email body
        msg.attach(MIMEText(email_body_template.format(name=name, company_name=company_name), "plain"))

        # Attach the resume file
        with open(resume_file, "rb") as f:
            attachment = MIMEApplication(f.read(), _subtype="pdf")
            attachment.add_header('Content-Disposition', 'attachment', filename=resume_file)
            msg.attach(attachment)

        # Connect to Gmail's SMTP server
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(sender_email, app_password)
            server.send_message(msg)
            
        print(f"✅ Successfully sent email to {name} at {company_name}.")
        return True
    except FileNotFoundError:
        print(f"❌ Failed to send email to {name} at {company_name}. Error: Resume file '{resume_file}' not found.")
        return False
    except Exception as e:
        print(f"❌ Failed to send email to {name} at {company_name}. Error: {e}")
        return False

def main():
    """
    Main function to read data and send emails in batches.
    Usage: python send_emails.py <day_number> <batch_size>
    """
    # Check for command-line arguments
    if len(sys.argv) < 3:
        print("Usage: python send_emails.py <day_number> <batch_size>")
        sys.exit(1)

    try:
        day_number = int(sys.argv[1])
        batch_size = int(sys.argv[2])
    except ValueError:
        print("Error: day_number and batch_size must be integers.")
        sys.exit(1)

    try:
        # Read data from the Excel sheet
        df = pd.read_excel(excel_file)
        
        if df.empty:
            print("The Excel file is empty. Please check your data.")
            return

        total_entries = len(df)
        start_index = (day_number - 1) * batch_size
        end_index = start_index + batch_size

        if start_index >= total_entries:
            print(f"No emails to send for Day {day_number}. All emails have been sent.")
            return

        # Select the slice of the DataFrame for the current batch
        batch_df = df.iloc[start_index:end_index]
        
        print(f"Found {total_entries} total entries. Preparing to send {len(batch_df)} emails for Day {day_number}...")
        
        for index, row in batch_df.iterrows():
            name = row.get("Name")
            company_name = row.get("CompanyName")
            email = row.get("Email")

            if pd.isna(name) or pd.isna(company_name) or pd.isna(email):
                print(f"Skipping row {index + 1} due to missing data.")
                continue

            send_personalized_email(name, company_name, email)
            
            # Pause for 5 seconds to avoid being flagged as a bot
            time.sleep(5)

        print(f"\nEmail campaign for Day {day_number} finished!")
    except FileNotFoundError:
        print(f"Error: The file '{excel_file}' was not found. Please check the file name and path.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
