import smtplib

def sendotp(email,otp,item_id,coins):
    TO = email
    SUBJECT = 'Request'
    TEXT ="you got one request,"+otp+"item i="+item_id+"no of coins="+coins
     
    print(TEXT)
    # Gmail Sign In
    gmail_sender = "moulalicce225@gmail.com"
    gmail_passwd = "yrvdvlpdoqhpcrhe"

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login(gmail_sender, gmail_passwd)

    BODY = '\r\n'.join(['To: %s' % TO,
                        'From: %s' % gmail_sender,
                        'Subject: %s' % SUBJECT,
                        '', TEXT])
    print("mail sent")
    try:
        server.sendmail(gmail_sender, [TO], BODY)
        print ('email sent')
    except:
        print ('error sending mail')

    server.quit()


def sendotp2(email,otp,item_id,coins):
    TO = email
    SUBJECT = 'Request'
    TEXT ="you got one request,"+str(otp)+"item i="+str(item_id)+"no of coins="+str(coins)
     
    print(TEXT)
    # Gmail Sign In
    gmail_sender = "moulalicce225@gmail.com"
    gmail_passwd = "yrvdvlpdoqhpcrhe"

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login(gmail_sender, gmail_passwd)

    BODY = '\r\n'.join(['To: %s' % TO,
                        'From: %s' % gmail_sender,
                        'Subject: %s' % SUBJECT,
                        '', TEXT])
    print("mail sent")
    try:
        server.sendmail(gmail_sender, [TO], BODY)
        print ('email sent')
    except:
        print ('error sending mail')

    server.quit()