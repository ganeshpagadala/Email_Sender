import send_single_email

#create a bulk email_sender
def bulkEmailSender(emails:list ,subject:str, body:str):
    for email in emails:
        #call the single email sender function
        send_single_email.single_email_sender(to_email = email, 
                                              subject = subject,
                                              body = body
                                              )
        
