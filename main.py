#SMTP - Simple Mail Transfer Protocol

import send_single_email
import send_bulk_emails


#main function to test the email sending functionality
if __name__ == "__main__":
    print("Welcome to the Email Sender Application....!!")
    subject = input("Enter the subject of the email: ")
    body = input("Enter the body of the email: ")
    choice = input("Please Select Your Operation :\n  1.Single Email \n  2.Bulk Email \n ").strip().lower()
    if choice == '1':
        email = input("Enter the email address to send the email: ")
        send_single_email.single_email_sender(
            to_email = email, 
            subject  =  subject, 
            body     =  body
            )
    elif choice == '2':
        emails = list(map(str, input("Enter the email addresses separated bu comma: ").strip().split(',')))
        send_bulk_emails.bulkEmailSender(
            emails = emails, 
            subject   = subject, 
            body      = body
            )
    else:
        print("Invalid Choice...!! Please Select a Valid Operation \n Choose 1 or 2")