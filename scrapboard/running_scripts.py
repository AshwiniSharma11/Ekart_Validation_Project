import boto3
import configparser
from datetime import datetime
import os 
import csv
import smtplib
from email.mime.text import MIMEText

config = configparser.ConfigParser()
config.read('config.ini')
access_key = config['aws']['access_key']
secret_key = config['aws']['secret_key']
bucket_name = config['aws']['bucket_name']


s3 = boto3.client(
    "s3",
    aws_access_key_id = access_key,
    aws_secret_access_key = secret_key
)

today_date = datetime.today().date()
# date = datetime.today().strftime("%Y%m%d").date()
# print(date)
current_date = datetime.today().strftime("%Y-%m-%d_%H:%M")

date = '20250823'

Temp_Folder = "s3_orderfiles"
os.makedirs(Temp_Folder, exist_ok=True)
Error_folder = "Error_Files"
os.makedirs(Error_folder, exist_ok=True)
error_file_path = os.path.join(Error_folder, "error_records.csv")

objects = s3.list_objects_v2(Bucket = bucket_name, Prefix = f'incoming_files/{date}/')

# local_files = []
# s3_file_folder = []
# for obj in objects.get('Contents', []):
#     key = obj['Key']
#     if key.endswith('.csv'):
#         local_path = os.path.join(Temp_Folder, os.path.basename(key))
#         s3.download_file(bucket_name, key, local_path)
#         local_files.append(local_path)
#     if key.endswith('/'):
#         s3_file_folder.append(key)
# print(local_files)
# print(s3_file_folder)

with open("product_master.csv", "r", newline = "", encoding = "utf-8") as master_list:
    ml_reader = csv.reader(master_list)
    ml_header = next(ml_reader)
    ml_prod_list = []
    for ml_line in ml_reader:
        ml_temp_list = []
        prod_dict = {}
        for i in range(len(ml_line)):
            ml_temp_list.append((ml_header[i],ml_line[i]))
            prod_dict.update(ml_temp_list)
        ml_prod_list.append(prod_dict)
    # print('prod list, ',ml_prod_list)

    prod_id_list = []
    for products in ml_prod_list:
        prod_id_list.append(products.get('product_id'))
    # print('prod id, ',prod_id_list)
    
    
    
success_files = 0
error_files = 0
for file in os.listdir(Temp_Folder):
    # print(file)
    file_path = os.path.join(Temp_Folder, file)
     
    
    with open(file_path, 'r', newline = "", encoding = "utf-8") as trans_file:
          
        reader = csv.reader(trans_file)
        header = next(reader)
        # print('Header: ',header)
        
        with open(error_file_path, "w", newline = "", encoding = "utf-8") as error_file:
            writer = csv.writer(error_file)
            writer.writerow(['order_id', 'order_date', 'product_id', 'quantity', 'sales', 'city', 'Error'])
            
            
            line_no = 0
            rejected = False
            
            for line in reader:
                # print(line[5])
                errors = []
                line_no += 1
                order_id, order_date, product_id, quantity, sales, city = line[0], line[1], line[2], line[3], line[4], line[5]
                
                def correct_price(pd_id, qty):
                    prod_price = ''
                    for k in ml_prod_list:
                        if k.get('product_id') == pd_id:
                            prod_price = int(k.get('price'))
                            # print(type(prod_price))
                            # print(type(qty))
                            qty = int(qty)
                            print('file', file)
                            if qty*prod_price == int(sales):
                                return True
                            else:
                                return False
                
                def correct_date(dt, od_dt):
                    dt = datetime.strptime(dt, "%Y%m%d").date()
                    if od_dt.strip():
                        od_dt = datetime.strptime(od_dt, "%m/%d/%Y").date()
                        if dt >= od_dt:
                            return True
                        else:
                            return False
                    else:
                        return False
                
                cor_sale = correct_price(product_id, quantity)    
                print(cor_sale)   
                
                cor_date = correct_date(date, order_date)
                print(cor_date)
                
                if not cor_date:
                    print(f'Date Error record in file {file} at line no. {line_no}')
                    errors.append(('Date Error'))
                if not product_id in prod_id_list:
                    print(f'Product ID Mismatch Error record in file {file} at line no. {line_no}')
                    errors.append(('Product ID Mismatch'))
                if not cor_sale:
                    print(f'Sales Amount Error in file {file} at line no. {line_no}')
                    errors.append('Sales Amount')
                if city not in ['Bangalore','Mumbai']:
                    print(f'City Mismatch Error record in file {file} at line no. {line_no}')
                    errors.append('City Mismatch')
                if errors:
                    line.append("; ".join(errors))
                    writer.writerow(line)
                    rejected = True
                
            if rejected: 
                error_files += 1
            else:
                success_files += 1
        # if rejected:
        #     s3.upload_file(file_path, bucket_name, f"rejected_files/{date}/{file}")
        #     s3.upload_file(error_file_path, bucket_name, f"rejected_files/{date}/error_records_{current_date}.csv")
print(success_files)
print(error_files)

email = config['email']['mail_id']
receiver = config['email']['receiver_id']
password = config['email']['password']

def send_email(to, subject, body):
    msg = MIMEText(body)
    msg['From'] = email
    msg['To'] = to
    msg['Subject'] = subject
    
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(email, password)
        server.send_message(msg)
        print("Email sent successfully")
        
email_subject = (f"File Verification Report for {today_date}")
email_body = (f"Hi Sir, \n\n"
f"Here is the Report for the validation of the order transaction records for the date {today_date}.\n\n\n\n"
f"SUCCESSFUL FILES: {success_files}\n"
f"REJECTED FILES: {error_files}")
send_email(receiver, email_subject, email_body)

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
