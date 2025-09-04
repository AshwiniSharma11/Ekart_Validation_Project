from datetime import datetime
import configparser
import smtplib
from email.mime.text import MIMEText
from loguru import logger

config = configparser.ConfigParser()
config.read('config.ini')
email = config['email']['mail_id']
receiver = config['email']['receiver_id']
password = config['email']['password']

def send_email(to, today_date, success_files, error_files):
    try:
        subject = (f"File Verification Report for {today_date}")
        body = (f"Hi Sir, \n\n"
        f"Here is the Report for the validation of the order transaction records for the date {today_date}.\n\n\n\n"
        f"SUCCESSFUL FILES: {success_files}\n"
        f"REJECTED FILES: {error_files}\n\n"
        f"The corresponding files can be found in the links below\n\n"
        f"Success Files: https://ap-south-1.console.aws.amazon.com/s3/buckets/ekart-python-automation?region=ap-south-1&bucketType=general&prefix=success_files/&showversions=false\n\n"
        f"Rejected Files: https://ap-south-1.console.aws.amazon.com/s3/buckets/ekart-python-automation?region=ap-south-1&bucketType=general&prefix=rejected_files/&showversions=false\n")
        
        msg = MIMEText(body)
        msg['From'] = email
        msg['To'] = to
        msg['Subject'] = subject
        
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(email, password)
            server.send_message(msg)
        
        logger.info(f"Email Sent Successfully")
        
    except Exception as e:
        logger.error(f"There was an Error {e} in sending Email")
        
    finally:
        logger.info(f"Email Process done")
        
        

# email_body = f"""
# <html>
#   <body>
#     <p>Hi Sir,</p>

#     <p>
#       Here is the Report for the validation of the order transaction records for the date 
#       <b>{today_date}</b>.
#     </p>

#     <p>
#       <b>SUCCESSFUL FILES:</b> {success_files}<br>
#       <b>REJECTED FILES:</b> {error_files}
#     </p>

#     <p>Regards,<br>
#     Your Automation Script</p>
#   </body>
# </html>
# """

if __name__ == "__main__":
    today_date = datetime.today().date()
    success_files = 5
    error_files = 1
    send_email(receiver, today_date, success_files, error_files)