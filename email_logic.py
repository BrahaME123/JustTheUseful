import imaplib
import email

user = 'USER_EMAIL'

password = 'USER_PASSWORD'
imap_url = 'imap.gmail.com'

def get_important_emails(msg):
    #the functio receives the parts of the email
    if msg.is_multipart():
        return get_important_emails(msg.get_payload(0))
    else:
        return msg.get_payload(None, True)
    
    
    
    