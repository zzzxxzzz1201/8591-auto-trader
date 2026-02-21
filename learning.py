import mysql.connector
from mysql.connector import Error
import random
import string
import mysql_api
import cookie_manager
from pprint import pprint
import time
import sys
import os
from dotenv import load_dotenv
load_dotenv()

if __name__ == '__main__':
    random.seed()   #隨機時間
    #connect = mysql_api.connect('140.118.175.175', 'a8591', 'test', 'M10815095')
    connect = mysql_api.connect('localhost', 'a8591', 'root', 's10000210')  # test是對方開放連線的帳戶
    unreceive_list = list()
    store_infromation = list()
    cookie_content, account_id = cookie_manager.get_cookies()
    if not cookie_content or not account_id:
        print("無法取得 cookie 或帳號，程式結束")
        sys.exit(1)
    print(f"已取得帳號: {account_id}")
    cookie_information = mysql_api.select(connect,"select last_finish_item_id,last_cancel_item_id from account_8591 where account = '%s'"%account_id)

    if not cookie_information:
        print("沒有此帳號資料")
        sys.exit(0)

    last_finish_item_id = cookie_information[0][0] #要再寫函數
    last_cancel_item_id = cookie_information[0][1] #要再寫函數
    unreceive_list = mysql_api.select(connect,"select item_id from transaction_record where state = 0")
    if unreceive_list:
        for i in range(0,len(unreceive_list)):
            unreceive_list[i] = (unreceive_list[i][0])
    store_infromation = mysql_api.select(connect,"select store_id from store")
    if store_infromation:
        for i in range(0,len(store_infromation)):
            store_infromation[i] = (store_infromation[i][0])
    mysql_api.fresh_store(connect, cookie_content, store_infromation)
    time.sleep(2)
    '''while(True):
        if mysql_api.new_transaction(connect, cookie_content, unreceive_list):
            time.sleep(1)
            mysql_api.fresh_store(connect, cookie_content, store_infromation)#如果有交易檢查store哪一筆交易被執行
        #print(unreceive_list)
        time.sleep(2)
        last_finish_item_id = mysql_api.get_finish(connect,cookie_content,last_finish_item_id,unreceive_list,account=account_id)
        time.sleep(2)
        last_cancel_item_id = mysql_api.get_cancel(connect, cookie_content, last_cancel_item_id, unreceive_list,account=account_id)
        time.sleep(int(random.uniform(15,20)))'''




    '''item_list1 = ["[7天]超級瞬移之石","199等級以下經驗值 2倍券 1回使用券","高級藥水 X100"] #商品種類
    title = "練功組合包"  #商品名稱
    mysql_api.set_store(connect,cookie_content,title, 10, 2,item_list1 ,server='艾麗亞', number_of_groups = 1, account=account_id)''' #販賣商店number_of_groups代表每筆交易序號數量
    mysql_api.delete_store(connect,cookie_content,'2367053480') #刪商店  一定要用字串  不然會錯

    connect.close()

    # mysql_api.load_serial_to_database(connect)放序號清單
    #list_serial = mysql_api.serial_generation(connect,12000)  隨機序號
    #print(list_serial)
    #mysql_api.insert_serial(connect,list_serial)

    #mysql_api.insert(connect,"insert into account_8591 (account,password) values('a123456789','a123456789')") #輸入帳號密碼