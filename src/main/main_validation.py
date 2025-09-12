import src
print(src.__version__)


# import boto3
# import configparser
# from datetime import datetime
# import os 
# import csv
# import smtplib
# from email.mime.text import MIMEText
# from loguru import logger
# import s3_files_scripts as s3_files_scripts
# import validation_functions as validation_functions
# import email_scripts as email_scripts

# config = configparser.ConfigParser()
# config.read('config.ini')
# access_key = config['aws']['access_key']
# secret_key = config['aws']['secret_key']
# bucket_name = config['aws']['bucket_name']

# date = datetime.today().strftime("%Y%m%d")
# current_date = datetime.today().strftime("%Y-%m-%d_%H:%M")
# today_date = datetime.today().date()

# Temp_Folder = "files\s3_orderfiles"
# Error_folder = "files\Error_Files"

# try: 
#     s3 = s3_files_scripts.s3_client(access_key, secret_key)
#     logger.info(f'"s3_files_scripts_test.s3_client()" ran successfully')
#     s3_files_scripts.s3_file_download(s3)
#     logger.info(f'"s3_files_scripts_test.s3_file_download()" ran successfully')
    
# except Exception as e:
#     logger.error(f'An Error "{e}" occured while calling "s3_files_scripts_test.s3_client()" And/Or "s3_files_scripts_test.s3_file_download()"')

# try:
#     ml_prod_list, prod_id_list = validation_functions.master_list()
#     logger.info(f'"validation_functions_test.master_list()" ran successfully')
#     # print('prod list, ',ml_prod_list)
#     # print('prod id, ',prod_id_list)
    
# except Exception as e:
#     logger.error(f'An Error "{e}" occured while calling "validation_functions_test.master_list()"')

# success_files = 0
# error_files = 0

# try:
#     for file in os.listdir(Temp_Folder):
#         # print(file)
#         file_path = os.path.join(Temp_Folder, file)
#         error_file_path = os.path.join(Error_folder, f"error_records_{file}")
        
#         with open(file_path, 'r', newline = "", encoding = "utf-8") as trans_file:
            
#             reader = csv.reader(trans_file)
#             header = next(reader)
#             # print('Header: ',header)
            
#             with open(error_file_path, "w", newline = "", encoding = "utf-8") as error_file:
#                 writer = csv.writer(error_file)
#                 writer.writerow(['order_id', 'order_date', 'product_id', 'quantity', 'sales', 'city', 'Error'])
                
                
#                 line_no = 0
#                 rejected = False
                
#                 for line in reader:
                    
#                     errors = []
#                     line_no += 1
#                     order_id, order_date, product_id, quantity, sales, city = line[0], line[1], line[2], line[3], line[4], line[5]
                    
#                     cor_sale = validation_functions.correct_price(product_id, quantity, sales, ml_prod_list)    
#                     # print(cor_sale)   
                    
#                     cor_date = validation_functions.correct_date(date, order_date)
#                     # print(cor_date)
                    
#                     if not cor_date:
#                         logger.info(f'Date Error record in file "{file}" at line no. "{line_no}"')
#                         errors.append(('Date Error'))
#                     if not product_id in prod_id_list:
#                         logger.info(f'Product ID Mismatch Error record in file "{file}" at line no. "{line_no}"')
#                         errors.append(('Product ID Mismatch'))
#                     if not cor_sale:
#                         logger.info(f'Sales Amount Error in file "{file}" at line no. "{line_no}"')
#                         errors.append('Sales Amount')
#                     if city not in ['Bangalore','Mumbai']:
#                         logger.info(f'City Mismatch Error record in file "{file}" at line no. "{line_no}"')
#                         errors.append('City Mismatch')
#                     if errors:
#                         line.append("; ".join(errors))
#                         writer.writerow(line)
#                         rejected = True
                    
#                 if rejected: 
#                     error_files += 1
#                 else:
#                     success_files += 1
        
#         try:
#             s3_files_scripts.s3_file_upload(s3, rejected, file, file_path, error_file_path)
#             logger.info(f'"s3_files_scripts.s3_file_upload()" ran successfully')

#         except Exception as e:
#             logger.error(f'An Error "{e}" occured while calling "s3_files_scripts.s3_file_upload()"')
       
                        
#     logger.info(f'Validation ran successfully')

                    
# except Exception as e:
#     logger.error(f'An Error "{e}" occured while doing Validation')

            
# email = config['email']['mail_id']
# receiver = config['email']['receiver_id']
# password = config['email']['password']

# try:
#     email_scripts.send_email(receiver, today_date, success_files, error_files)    
#     logger.info(f'"email_scripts.send_email()" ran successfully')

# except Exception as e:
#       logger.error(f'An Error "{e}" occured while calling "email_scripts.send_email()"') 
      
# logger.info(f'Validation process is completed') 