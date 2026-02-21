import mysql.connector
from mysql.connector import Error
import random
import string
import mysql_api
from pprint import pprint
import time
import sys
import os
from dotenv import load_dotenv
load_dotenv()

if __name__ == '__main__':
    connect = mysql_api.connect(os.getenv("mysqlIp"), os.getenv("mysqlDatabase"), os.getenv("mysqlAccount"), os.getenv("mysqlPassword"))
    mysql_api.load_serial_to_database(connect) 