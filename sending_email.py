'''Sending Emails using python using email.mime'''
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.text import MIMEText
from pathlib import Path
from string import Template
import config


# 1. create the message object
message = MIMEMultipart()

# 1.1 define the message headers
message["From"] = f"James Kekeli <{config.EMAIL}>"
message["To"] = config.EMAIL
message["Subject"] = "Test Email from Python"

# 1.2 define the message body (email.mime.text,image)
message_template = Template(Path("email.html").read_text(encoding="utf-8"))
email_body = message_template.substitute(
    {"name": "James Kekeli", "webproject": "Mine Master"})

attachment_image = MIMEImage(Path("school.jpg").read_bytes())
attachment_image.add_header("content-disposition",
                            "attachment; filename=School.jpg")
message.attach(MIMEText(email_body, "html"))
message.attach(attachment_image)

# 2. Set up email server to send email using smtplib
context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as smtp_server:
    # 2.1 establish client-server connection
    # smtp_server.ehlo()
    # 2.2 start TLS encryption
    # smtp_server.starttls()
    # 2.3 login to the email account
    smtp_server.login(config.EMAIL, config.APP_PASSWORD)
    # 2.4 send the email
    smtp_server.send_message(message)
    # 2.5 check status
print("Email sent successfully!")
