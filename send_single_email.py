#Importing Modules
import smtplib #For Simple Mail Transfer Protocal
from email.mime.text import MIMEText #For creating text/plain email messages
from email.mime.multipart import MIMEMultipart #For creating multipart email messages

#configuration
SENDER_EMAIL = "sriganeshpagadala08@gmail.com"
SENDER_PASSWORD = "oeim ecfn sbgb wnhn" # This is a placeholder for the actual password
SMTP_SERVER = "smtp.gmail.com" # SMTP server for Gmail
SMTP_PORT = 587 # Port for TLS

#creating single email sender function
def single_email_sender(to_email : str, subject : str , body : str):
# Create the email message
    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))


    # Attempt to send the email
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)  # Create an SMTP server object
        server.starttls()  # Upgrade the connection to a secure encrypted SSL/TLS connection
        server.login(SENDER_EMAIL, SENDER_PASSWORD)  # Login to the email account
        server.sendmail(SENDER_EMAIL, to_email, msg.as_string())  # Send the email
        server.quit()  # Close the connection to the SMTP server
        
        
        print(f"Email sent successfully to {to_email}")

    except Exception as e:
        print(f"Failed to send email to { to_email}: and error {e} ")