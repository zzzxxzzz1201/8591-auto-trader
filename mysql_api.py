import mysql.connector
from mysql.connector import Error
from pprint import pprint
import time
import re
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os

from dotenv import load_dotenv
load_dotenv()

def extract_account_from_cookies(cookie_str):
    """從 cookie 字串解析帳號（支援 v3 login_encrypt 和舊版 login_name）"""
    match = re.search(r'login_encrypt=([^;]+)', cookie_str)
    if match:
        return match.group(1).strip()
    match = re.search(r'login_name=([^;]+)', cookie_str)
    if match:
        return match.group(1).strip()
    return None

def connect(host,database,user,password,charset = 'utf8',port = 3306):
    '''使用方法範例: connect = mysql_connect('localhost','cmdev','root','s12344567')'''
    if(not( isinstance(host,str) and isinstance(database,str) and isinstance(user,str) and isinstance(password,str) and isinstance(charset,str) and isinstance(port,int))):
        print("輸入型態錯誤")
        return
    try:
    # 連接 MySQL/MariaDB 資料庫
        connection = mysql.connector.connect(
        host=host,          # 主機名稱            # //localhost是127.0.0.1代表連接自己的電腦(伺服器)
        port = port,
        database=database, # 資料庫名稱 可以試:'a8591'
        user=user,        # 帳號   可以試:'test',
        password=password,# 密碼   可以試:'M10815095'
        charset = charset )

        if connection.is_connected():

            # 顯示資料庫版本
            db_Info = connection.get_server_info()
            print("資料庫版本：", db_Info)

            # 顯示目前使用的資料庫
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print("已經連線到資料庫：", record)
            
    except Error as e:
        print("資料庫連接失敗：", e)
        return None
    finally:
        if 'cursor' in locals():
            cursor.close()
    return connection

def select(connection,selcet_str):                   #一般的query也用這個
    '''mysql_api.select(connect,"select * from cmdev.dept")'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return
    list_data = []
    try:

    # 查詢資料庫
        cursor = connection.cursor()
        cursor.execute(selcet_str)
        list_data = cursor.fetchall()
        #print("資料筆數：", cursor.rowcount)
        #pprint(list_data)

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()
    return list_data
        
def select_print(connection,selcet_str):                   #一般的query也用這個
    '''mysql_api.select(connect,"select * from cmdev.dept")'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return
    list_data = []
    try:

    # 查詢資料庫
        cursor = connection.cursor()
        cursor.execute(selcet_str)
        list_data = cursor.fetchall()
        print("資料筆數：", cursor.rowcount)
        pprint(list_data)

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()
    return list_data

def select_get(connection,selcet_str,list_data = []):                   #回傳區域變數不知道會不會有問題 所以改用此方法
    '''mysql_api.select(connect,"select * from cmdev.dept")'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return
    try:

    # 查詢資料庫
        cursor = connection.cursor()
        cursor.execute(selcet_str)
        temp_data = cursor.fetchall()
        print("資料筆數：", cursor.rowcount)
        for i in range(0,len(temp_data)):
          list_data.append(temp_data[i])


    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()
        #print(id(list_data))
        #return list_data

def insert(connection,selcet_str):
    '''mysql_api.select(connect,INSERT INTO persons (name, age, city) VALUES (%s, %s, %s);)'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return

    try:

    # 查詢資料庫

        cursor = connection.cursor()
        cursor.execute(selcet_str)
        connection.commit()

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

    #此為特別寫法(佔位符p213) sql = "INSERT INTO persons (name, age, city) VALUES (%s, %s, %s);"
    #new_data = ("Jack", 13, "Kaohsiung")
    #cursor = connection.cursor()
    #cursor.execute(sql, new_data) 此為特別寫法(佔位符p213)

def update(connection,selcet_str):
    '''mysql_api.select(connect,INSERT INTO persons (name, age, city) VALUES (%s, %s, %s);)'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return

    try:

    # 查詢資料庫

        cursor = connection.cursor()
        cursor.execute(selcet_str)
        connection.commit()

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

def delete(connection,selcet_str):
    '''mysql_api.select(connect,INSERT INTO persons (name, age, city) VALUES (%s, %s, %s);)'''
    if(not(isinstance(connection,mysql.connector.connection_cext.CMySQLConnection)and isinstance(selcet_str,str))):
        print("輸入引數型態錯誤")
        return

    try:

    # 查詢資料庫

        cursor = connection.cursor()
        cursor.execute(selcet_str)
        connection.commit()

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

def serial_generation(connect,num):
    import random
    list_serial = list()
    item_list = list()
    item_in_database = select(connect,"select * from serial_name_list")
    for i in item_in_database:
        item_list.append(i[0].strip('\n'))
    print(item_list[:])
    #with open('Mysql_function\\item.txt','rt',encoding="utf-8") as fin:
        #for item in fin.readlines():
            #item_list.append(item.strip('\n'))
    random.seed()
    list_serial = list()
    list_serial_char = [chr(x) for x in range(48, 98) if (x >= 48 and x <= 57) or ((x >= 65) and (x <= 90))]
    len1 = len(list_serial_char)
    len2 = len(item_list)
    for v in range(0,num):
        item_serial = str()
        for x in range(0, 20):
            item_serial += (list_serial_char[int(random.random() * len1)])
        random_item = item_list[int(random.random() * len2)]
        list_serial.append([random_item,item_serial])
    return list_serial

def insert_serial(connection,list_serial):
        for x in list_serial:
            #print(x[0],x[1])
            selcet_str = "insert into alive_serial_number(item,serial) value(\'%s\',\'%s\')"%(x[0],x[1])
            insert(connection, selcet_str)


def print_alive_serial(connection,selcet_str):   #印出目前的有效序號
    '''印出目前的有效序號'''
    if (not (isinstance(connection, mysql.connector.connection_cext.CMySQLConnection) and isinstance(selcet_str, str))):
        print("輸入引數型態錯誤")
        return
    list_data = []
    try:

        # 查詢資料庫
        cursor = connection.cursor()
        cursor.execute(selcet_str)
        list_data = cursor.fetchall()
        print("資料筆數：", cursor.rowcount)
        for a in list_data[:]:
            if(a[3] == 0):
                print(a[0],a[1],a[2].isoformat(),"未登錄拍賣",sep = '  ')
            else:
                print(a[0],a[1],a[2].isoformat(),"已登記販賣",sep = '  ')

    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()
    return list_data



def load_serial_to_database(connect,serial_list_file = os.getenv("item")):#輸入序號清單到資料庫
    '''輸入序號清單到資料庫'''
    pprint(serial_list_file)
    with open(serial_list_file,'rt',encoding='utf-8') as fin:
        try:
            cursor = connect.cursor()
            cursor.execute("SET SQL_SAFE_UPDATES = 0")  #不能同時執行兩個敘述
            connect.commit()
            cursor.execute("truncate table serial_name_list")
            connect.commit()
            for x in fin.readlines():
                insert(connect,"insert into serial_name_list(serial_name) values(\'%s\')"%x.strip('\n'))
        except Error as e:
            print("資料庫連接失敗或輸入sql敘述有誤：", e)




def get_table_info(connection,table_str):
    '''table_str是表格名稱'''
    if (not (isinstance(connection, mysql.connector.connection_cext.CMySQLConnection) and isinstance(table_str, str))):
        print("輸入引數型態錯誤")
        return

    try:

        # 查詢資料庫

        cursor = connection.cursor()
        cursor.execute("desc "+table_str)
        list_data = cursor.fetchall()
        print(list_data)
    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

def get_database_info(connection):
    '''table_str是表格名稱'''
    if (not (isinstance(connection, mysql.connector.connection_cext.CMySQLConnection))):
        print("輸入引數型態錯誤")
        return
    try:
         # 查詢資料庫
        cursor = connection.cursor()
        cursor.execute("show databases")
        list_data = cursor.fetchall()
        print(list_data)
        cursor.execute('select * from information_schema.SCHEMATA ')
        list_data = cursor.fetchall()
        print('------------------------------------------------------------------------------')
        print(list_data)
    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

def show_create_database(connection,table_str):
    '''table_str是表格名稱'''
    if (not (isinstance(connection, mysql.connector.connection_cext.CMySQLConnection) and isinstance(table_str, str))):
        print("輸入引數型態錯誤")
        return

    try:

        # 查詢資料庫

        cursor = connection.cursor()
        cursor.execute('show create database '+table_str)
        list_data = cursor.fetchall()
        print(list_data)
    except Error as e:
        print("資料庫連接失敗或輸入sql敘述有誤：", e)

    finally:
        if 'cursor' in locals():
            cursor.close()
def set_store(connect,cookie_content,title , price,num,item_list = None,server ='艾麗亞',number_of_groups = 1, account = None ): #創建賣場
    '''number_of_groups 每筆交易物品數量'''
    if item_list is None:
        item_list = []
    if(len(title)>40):
        print('輸入title字元數大於40')
        return
    server_dict = {'艾麗亞': 862, '普力特': 863, '琉德': 883, '優伊娜': 913, '愛麗西亞': 944, '殺人鯨': 984, '燃燒': 32496,'Reboot': 19860, '其他': 860}
    if server not in server_dict.keys():
        print(server,':無此server')
    serial_list = select(connect,"select * from serial_name_list")
    for a in range(0,len(serial_list)):
        serial_list[a] = serial_list[a][0]
    for i in item_list:
        if not i in serial_list:
            print('%s 不在序號商品列中'%i)
            return
    for j in item_list:
        total_num = len(select(connect,"select * from alive_serial_number where item = \'%s\' && be_used = 0"%j))
        if total_num < num*number_of_groups:
            print("商品:",j,'交易數量大於庫存所以無法建立賣場')
            return
    have = select(connect,"select * from production_name_to_serial where product_name = \'%s\'"%title)#這個have後面還會用到，判斷是否要建立production_name_to_serial資料
    if(len(have) == 0):
        if len(item_list) == 0:
            print('缺少item_list無法建立資料庫')
            return
    else:
        title_item_list = select(connect,"select * from product_name_sell_item where product_name = \'%s\' "%title)
        if len(item_list) == 0 and len(title_item_list) != 0: ##若沒有輸入tiem_list但是title已經有在資料庫則調用
            pass
        elif len(title_item_list) == len(item_list):  ##輸入的item_list資料庫相同能與許建立賣場
            if len(item_list) == 0:
                print("商品項不能為空")
                return
            for b in range(0, len(title_item_list)):
                title_item_list[b] = title_item_list[b][1]
            for x in title_item_list:
                if x not in item_list:
                    print('title已經建立，且item_list不對')
                    return
        else:
            print('title已經建立，且item_list不對')
            return
    content = "此單為 %s\n\n序號到期日：只要這張單子能下標都視為當日可以使用\n\n若【購買當日】發生序號過期問題,經查證後會無條件退費給買家,可不必擔心後續產生的問題\n\n下單後請盡速儲值並完成領收"%title
    server_dict = {'艾麗亞':862,'普力特':863,'琉德':883,'優伊娜':913,'愛麗西亞':944,'殺人鯨':984,'燃燒':32496,'Reboot':19860,'其他':860}
    if account is None:
        account = extract_account_from_cookies(cookie_content)
    if account is None:
        print("無法從 cookie 中解析帳號")
        return
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    form_data = {'server_id': server_dict[server],#伺服器
                 'ware_title': title, #標題
                 'price': price,
                 'ware_number': num,#庫存量
                 # 'imageSelect': ,
                 # 'imageSelectMobile':  ,
                 'text': content, #販賣內容
                 'deliveryTime': 2,#承諾交貨時間 1:15分鐘,2:30分鐘,4:2小時,5:5:小時
                 # 'specifyBuyerUserId': ,
                 'sForm': 'other',
                 # 'rec_price': ,
                 # 'rec_mobile_price': ,
                 # 'keywordData': ,
                 'pay_by': 0,
                 'invoice1': 0,
                 'invoice': 0,
                 'invoice_id': 0,
                 'awardsName': '彭政嘉',
                 # 'awardsNum': ,
                 'awardsTel': '0986008111', #自己的電話號碼
                 'postCity': 8,#發票中獎送的地址(縣市)
                 'postcode': 404,#發票中獎送的地址(郵遞區號)
                 'awardsAddress': '北平路二段30巷48號',#發票中獎送的地址
                 # 'phoneCode': ,
                 # 'rePhoneCode':,
                 'rec_agree': 1,
                 'recommend_day_id': 0,
                 'rec_gold_list': 1,
                 'bid-user': 9797,
                 'bid-rec': 0,
                 'bid-total01': 0,
                 'bid-total02': 0,
                 'module': 'publish',
                 'action': 'publish',
                 'ware_type': 1, #交易種類  1是道具
                 'game_id': 859,#遊戲種類  859楓之谷
                 'setTag[autoAppraise]': 1,
                 'setTag[autoRePost]': 1,
                 'setTag[appraiseSelect]': 1,
                 'setTag[appraiseContent][1]': '希望下次能交易~',
                 'UPLOAD_MAX': 5,
                 # 'item_id': ,
                 # 'prop_id': ,
                 # 'discount': ,
                 # 'is_set_store': ,
                 # 'account_type': ,
                 # 'account_type_name':,
                 # 'bind_device': ,
                 # 'is_set_account': ,
                 'prop_cate_id': 3942
                 # 'is_gash_up': ,
                 }
    url3 = 'https://www.8591.com.tw/publish-publishInfo.html?'
    resp = requests.post(url3,headers = test_header,data = form_data)#會回傳一個新的url
    time.sleep(2)
    #print(resp.text)
    result = re.search('ware_id=', resp.url)
    if result :
        store_id = resp.url[result.end():result.end()+10]
        if len(have) == 0:
            insert(connect,"insert into production_name_to_serial values(\'%s\',\'%d\',\'%d\')"%(title,price,number_of_groups))#創建標題對應雙品資料
            for x in item_list:
                insert(connect,"insert into product_name_sell_item values(\'%s\',\'%s\')"%(title,x))#創建該標題對應的item
        insert(connect,"insert into store(store_id,account_8591,product_name,in_stock) values(\'%s\',\'%s\',\'%s\',%d)"%(store_id,account,title,num))
        for i in item_list:
            update(connect,"update alive_serial_number set be_used = 1 where item = \'%s\' && be_used = 0 limit %d"%(i,number_of_groups*num))
        print('建立的商品編號是:',store_id)
        #print(resp.cookies)
        #print(resp.url)
        #print("-----------------------------------------------------------------------------------------")
        #insert(connect,"insert into production_name_to_serial values(\'%s\',\'%d\',\'%d\')" % (title, price, number_of_groups))
    else:
        print('輸入資料有錯')
        #print(resp.text)
        #print(resp.url)

def delete_store(connect,cookie_content,store_id): #刪除商店
    '''刪除商店'''
    if (not (isinstance(store_id, str))):
        print("輸入型態錯誤")
        return
    store_information = select(connect,"select store_id,product_name,in_stock from store where store_id =\'%s\'"%store_id)
    #print(store_information)
    if(len(store_information) == 0):
        print("無此序號賣場")
        return;
    store_infromation = [store_id]
    update_store(connect,cookie_content,store_infromation) #刪除前要先確定庫存數量對不對
    url3 = 'https://www.8591.com.tw/userPublish-index.html'
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}

    format_data = {'module': 'userPublish',
                'action': 'deleteWare',
                'status': 3,
                'id': store_id,
                #'stayRecommend':'',
                   }
    resp = requests.post(url3, headers=test_header, data=format_data)  # 會回傳一個新的url
    result = BeautifulSoup(resp.text,'html5lib')
    if result.find('div','succeed').text == "刪除成功":
        print(result.find('div','succeed').text)
        delete(connect,"delete from store where store_id = \'%s\'"%store_id)
        num = store_information[0][2]
        number_of_groups = select(connect,"select number_of_groups from production_name_to_serial where product_name =\'%s\' " %store_information[0][1])[0][0]
        item_list = select(connect, "select * from product_name_sell_item where product_name = \'%s\' " %store_information[0][1])
        for b in range(0, len(item_list)):
            item_list[b] = item_list[b][1]
        for i in item_list:
            update(connect,"update alive_serial_number set be_used = 0 where item = \'%s\' && be_used = 1 limit %d" % (i, number_of_groups * num))
        if len(select(connect,"select 1 from production_name_to_serial, store where production_name_to_serial.product_name = \'%s\'&& production_name_to_serial.product_name = store.product_name"%store_information[0][1])) == 0:
            delete(connect, "delete from product_name_sell_item where product_name = \'%s\'" %store_information[0][1])
            delete(connect, "delete from production_name_to_serial where product_name = \'%s\'" %store_information[0][1])
            print("刪除title資料")
    else:
        print(result.find('div','succeed').text)

def post_series(id,cookie_content,content):#將序號資訊丟到對話窗
    '''將序號資訊丟到對話窗'''
    url4 = "https://www.8591.com.tw/index.php?module=deal&action=detail&%1&dealStatus=2&id={0}&dealType=seller&".format(id)
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    use_data = {'content': content,
                'Submit': '我要留言',
                'module': 'deal',
                'action': 'dealLeaveWord',
                'wareId': id,
                'frontPage': 'module=deal&action=detail&%1&dealStatus=2&id={0}&dealType=seller'.format(id)}
    resp = requests.post(url4, headers=test_header, data=use_data)

def new_transaction(connect,cookie_content,unreceive_list):#接收到買家購買的資訊後(查看交易中表格)，透過get_series_and_transmit方法取得的資料庫序號並且用post_series方法丟到對話視窗，之後用confirm_transaction方法，按下已給商品按鈕
    '''接收到買家購買的資訊後(查看交易中表格)，透過get_series_and_transmit方法取得的資料庫序號並且用post_series方法丟到對話視窗，之後用confirm_transaction方法，按下已給商品按鈕'''
    url3 = 'https://www.8591.com.tw/deal-sell.html?dealStatus=2'
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url3, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    get_table = soup.find('table', 'tableBodre')
    row = 1
    result = get_table.find('tr', "tableContent Clear wareListbg%d" % (row))
    if result is None:
        print("no transcation    ",datetime.now())
        return False
    while (result):

        data = result.find_all('td')
        position_start = re.search("-道具", data[3].text)
        position_end = re.search("交易留言", data[3].text)
        if position_end is None:
            product_name = data[3].text[position_start.end():]
        else:
            product_name = data[3].text[position_start.end():position_end.start()]
        if not select(connect,"select * from production_name_to_serial where product_name = \'{}\'".format(product_name)): #這部判斷新進來的交易是不是store賣場的交易
            row += 1
            result = get_table.find('tr', "tableContent Clear wareListbg%d" % (row))
            continue
        item_id = data[0].text
        transaction_time = str(datetime.now().year) + '-' + data[2].text[0:5] + ' ' + data[1].text[5:]
        total_price = data[4].text[re.search('\$ ', data[4].text).end():]
        position_end = re.search("聯絡買家", data[5].text).start()
        position_start = re.search("No. ", data[5].text).end()
        buyer = data[5].text[position_start:position_end]
        unreceive_list.append(item_id)
        insert(connect,"insert into transaction_record(product_name,item_id,buyer,total_price) values(\'%s\',\'%s\',%s,%s)"%(product_name,item_id,buyer,total_price))
        print_serial = get_series_and_transmit(connect,item_id,product_name,total_price,buyer)
        post_series(item_id[1:],cookie_content,print_serial)
        time.sleep(2)
        confirm_transaction(item_id,cookie_content)
        row += 1  #這部可能不用
        result = get_table.find('tr', "tableContent Clear wareListbg%d" % (row))
        print("(新交易)--->","商品編號:",item_id," ","商品名稱:",product_name," ","總經額: ",total_price," ","交易時間: ",datetime.now())
        time.sleep(2)
    return True #如果是true就檢查store表格看是哪一筆交易被改變了
def get_series_and_transmit(connect,item_id,product_name,total_price,buyer):  #取得序號後push給買家
    '''取得序號後push給買家'''
    serial_str = str()
    num = int()
    result = select(connect,"select price ,number_of_groups from production_name_to_serial where product_name = \'%s\' "%(product_name))
    num = int(int(total_price)/result[0][0]) * result[0][1]
    result = select(connect,"select item from product_name_sell_item where product_name = \'%s\' " % (product_name))
    order = 1
    for i in range(0,len(result)):
        temp_serial = select(connect,"select serial from alive_serial_number where item = \'%s\' && be_used = 1 limit %d"%(result[i][0],num))
        for j in temp_serial:
            serial_str += str(order)+'. '+result[i][0]+'  '+ j[0] +'  '+str(datetime.now().date())+' '+str(datetime.now().hour)+':'+str(datetime.now().minute)+'\r\n'
            order += 1
            insert(connect, "insert into transmit_serial_number(serial,item_id,item,Buyer) values(\'%s\',\'%s\',\'%s\',%s)"%(j[0],item_id,result[i][0],buyer))
        delete(connect,"delete from  alive_serial_number where item = \'%s\' && be_used = 1 limit %d" % (result[i][0], num))
    serial_str = serial_str[:-1]
    return serial_str

def confirm_transaction(item_id,cookie_content):#案已給商品
    '''案已給商品'''
    url = "https://www.8591.com.tw/deal-detail.html?dealStatus=2&id={}&dealType=seller".format(item_id[1:])
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}

    resp = requests.get(url, headers=test_header)  # 會回傳一個新的url
    soup = BeautifulSoup(resp.text, 'html5lib')
    key = soup.find('input',{'name':'key'})

    format_data = {'invoice1': 3,
                    'invoice': 3,
                    'invoice_id': '162598',
                    'awardsName': '彭政嘉',
                    #'awardsNum':,
                    'awardsTel': '0986006111',
                    'postCity': 8,
                    'postcode': 404,
                    'awardsAddress': '北平路二段30巷48號',
                    #'phoneCode':,
                    #'rePhoneCode':,
                    '_invoice_change': 0,
                    '_invoice_change_default': 3,
                    'module': 'deal',
                    'action': 'consignment',
                    'dealStatus': 3,
                    'id': item_id[1:],
                    'key': key['value'],
                   }
    resp = requests.post(url, headers=test_header, data=format_data)  # 會回傳一個新的url
    result = BeautifulSoup(resp.text, 'html5lib')

def get_finish(connect,cookie_content,last_finish_item_id,unreceive_list,account = None):#檢查買家已領收商品
    '''檢查買家已領收商品'''
    if account is None:
        account = extract_account_from_cookies(cookie_content)
    url = "https://www.8591.com.tw/userCenter-deal.html?do=sell&type=3"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    soup = soup.find('table', 'tableBodre')
    result = soup.find_all('tr')
    target_item = {}
    # print(result[1].find('td',"tableContent refund-id").text)
    for i in range(1, len(result)):
        temp_time = result[i].find('td', "tableContent refund-new").text.strip()  # 取消時間
        finish_time = temp_time[:-5] + ' ' + temp_time[-5:]
        target_item[result[i].find('td', "tableContent refund-id").text] = finish_time
    has_transaction = False
    for j in unreceive_list:
        if j in target_item.keys():
            has_transaction = True
            last_finish_item_id = j
            del unreceive_list[unreceive_list.index(j)]
            insert(connect,"insert into finish_transaction_record(item_id,product_name,total_price,buyer) select item_id,product_name,total_price,buyer from transaction_record where item_id = \'{}\'".format(j))
            update(connect,"update finish_transaction_record set finish_time = \'{}\' where item_id = \'{}\'".format(target_item[j], j))
            insert(connect,"insert into finish_serial_number(item_id,item,serial,buyer) select item_id,item,serial,buyer from transmit_serial_number where item_id = \'{}\'".format(j))
            update(connect, "update finish_serial_number set finish_time = \'{}\' where item_id = \'{}\'".format(target_item[j], j))
            update(connect, "update transaction_record set state = 1 where item_id = \'{}\'".format(j))
            update(connect,"update account_8591 set last_finish_item_id = \'{}\' where account = '{}'".format(j, account))
            print("(已完成交易)--->", "商品編號:", j, ' ', "領收時間: ", target_item[j])  # 更改未領收表格的資料改成已領收或取消
    if not has_transaction:
        print("沒有已領收商品")
    return last_finish_item_id

def get_cancel(connect,cookie_content,last_cancel_item_id,unreceive_list,account = None):#檢查買家已取消商品
    '''檢查買家已取消商品'''
    if account is None:
        account = extract_account_from_cookies(cookie_content)
    url = "https://www.8591.com.tw/userCenter-deal.html?do=sell&type=4"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    soup = soup.find('table','tableBodre')
    result = soup.find_all('tr')
    target_item = {}
    #print(result[1].find('td',"tableContent refund-id").text)
    for i in range(1,len(result)):
        temp_time = result[i].find('td', "tableContent refund-new").text.strip()  # 取消時間
        finish_time = temp_time[:-5] + ' ' + temp_time[-5:]
        target_item[result[i].find('td', "tableContent refund-id").text] = finish_time
    has_transaction = False
    for j in unreceive_list:
        if j in target_item.keys():
            last_cancel_item_id = j
            del unreceive_list[unreceive_list.index(j)]
            insert(connect,"insert into cancel_transaction_record(item_id,product_name,total_price,buyer) select item_id,product_name,total_price,buyer from transaction_record where item_id = \'{}\'".format(j))
            update(connect,"update cancel_transaction_record set finish_time = \'{}\' where item_id = \'{}\'".format(target_item[j],j))
            insert(connect,"insert into cancel_serial_number(item_id,item,serial,buyer) select item_id,item,serial,buyer from transmit_serial_number where item_id = \'{}\'".format(j))
            update(connect,"update cancel_serial_number set finish_time = \'{}\' where item_id = \'{}\'".format(target_item[j], j))
            update(connect,"update transaction_record set state = 1 where item_id = \'{}\'".format(j))
            update(connect,"update account_8591 set last_cancel_item_id = \'{}\' where account = '{}'".format(j, account))
            print("(已取消交易)--->", "商品編號:", j, ' ', "取消時間: ", target_item[j])   #更改未領收表格的資料改成已領收或取消
    if not has_transaction:
        print("沒有已取消商品")
    return last_cancel_item_id

def fresh_store(connect,cookie_content,store_infromation):#更新表格store內容
    '''更新表格store內容'''
    url = "https://www.8591.com.tw/userPublish-index.html"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    store_dic = {}
    #now_store = []    #目前還有的商店(可能賣完剛好消失)
    #print(soup)
    #soup = soup.find("form",{"action id":"shopSubmit"})
    soup = soup.find_all("div","wm_tr")
    if soup[0].find("div","wm_four wm_pub tableTitle shop-row-four") == None:
        if  store_infromation:
            for i in store_infromation:
                default_delete_store(connect, i)
        return
    for i in soup:
        in_stock = i.find("div","wm_four wm_pub tableTitle shop-row-four").text.strip()
        data = i.find("div","wm_one wm_pub wm_title shop-row-one")
        data_string = data.find_all("div","div_game")[0].text.strip()
        id = data.find_all("div","div_game")[2].text.strip()
        #now_store.append(id[5:])
        view_first = re.search("瀏覽\(",data_string)
        view_end =  re.search("\)",data_string[view_first.end():])
        view = data_string[view_first.end():view_first.end() + view_end.start()]
        data_string = data_string[view_first.end() + view_end.end():]
        sale_first = re.search("銷量\(",data_string)
        sale_end = re.search("\)", data_string[sale_first.end():])
        sale = data_string[sale_first.end():sale_first.end() + sale_end.start()]
        store_dic[id[5:]] = {'view':view,'Sales':sale,'in_stock':in_stock}
    for i in store_infromation:
        if i not in store_dic.keys(): #and i != '2362483991': #2362483991我自己的賣場
            delete_store(connect,cookie_content,i)
        else:
            update(connect,"update store set view = {},Sales = {},in_stock = {} where store_id = \'{}\'".format(store_dic[i]['view'],store_dic[i]['Sales'],store_dic[i]['in_stock'],i))

def update_store(connect,cookie_content,store_infromation):#更新表格store內容
    '''更新表格store內容'''
    url = "https://www.8591.com.tw/userPublish-index.html"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    store_dic = {}
    #now_store = []    #目前還有的商店(可能賣完剛好消失)
    #print(soup)
    #soup = soup.find("form",{"action id":"shopSubmit"})
    soup = soup.find_all("div","wm_tr")
    if soup[0].find("div","wm_four wm_pub tableTitle shop-row-four") == None:
        if  store_infromation:
            for i in store_infromation:
                default_delete_store(connect, i)
        return
    for i in soup:
        in_stock = i.find("div","wm_four wm_pub tableTitle shop-row-four").text.strip()
        data = i.find("div","wm_one wm_pub wm_title shop-row-one")
        data_string = data.find_all("div","div_game")[0].text.strip()
        id = data.find_all("div","div_game")[2].text.strip()
        #now_store.append(id[5:])
        view_first = re.search("瀏覽\(",data_string)
        view_end =  re.search("\)",data_string[view_first.end():])
        view = data_string[view_first.end():view_first.end() + view_end.start()]
        data_string = data_string[view_first.end() + view_end.end():]
        sale_first = re.search("銷量\(",data_string)
        sale_end = re.search("\)", data_string[sale_first.end():])
        sale = data_string[sale_first.end():sale_first.end() + sale_end.start()]
        store_dic[id[5:]] = {'view':view,'Sales':sale,'in_stock':in_stock}
    for i in store_infromation:
        if i not in list(store_dic.keys()): #and i != '2362483991': #2362483991我自己的賣場
            pass
        else:
            update(connect,"update store set view = {},Sales = {},in_stock = {} where store_id = \'{}\'".format(store_dic[i]['view'],store_dic[i]['Sales'],store_dic[i]['in_stock'],i))

'''def get_finish(connect,cookie_content,last_finish_item_id,unreceive_list):#檢查買家已領收商品
    url = "https://www.8591.com.tw/userCenter-deal.html?do=sell&type=3"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    soup = soup.find('table','tableBodre')
    result = soup.find_all('tr')
    #print(result[1].find('td',"tableContent refund-id").text)
    if result[1].find('td',"tableContent refund-id").text != last_finish_item_id:
        update(connect,"update account_8591 set last_finish_item_id = \'{}\' where account = 'a123456789'".format(result[1].find('td',"tableContent refund-id").text)) #user name之後要改
        for i in range(1,len(result)):
            target_item = result[i].find('td', "tableContent refund-id").text
            if target_item != last_finish_item_id:
                if(target_item in unreceive_list):
                    del unreceive_list[unreceive_list.index(target_item)]   #從未領收清單移除
                    temp_time = result[i].find('td', "tableContent refund-new").text.strip()  #領收時間
                    finish_time = temp_time[:-5] + ' ' + temp_time[-5:]
                    insert(connect,"insert into finish_transaction_record(item_id,product_name,total_price,buyer) select item_id,product_name,total_price,buyer from transaction_record where item_id = \'{}\'".format(target_item))
                    update(connect,"update finish_transaction_record set finish_time = \'{}\' where item_id = \'{}\'".format(finish_time,target_item))
                    insert(connect,"insert into finish_serial_number(item_id,item,serial,buyer) select item_id,item,serial,buyer from transmit_serial_number where item_id = \'{}\'".format(target_item))
                    update(connect,"update finish_serial_number set finish_time = \'{}\' where item_id = \'{}\'".format(finish_time, target_item))
                    update(connect,"update transaction_record set state = 1 where item_id = \'{}\'".format(target_item))   #更改未領收表格的資料改成已領收或取消
                    print("(已領收完成)--->", "商品編號:", target_item,' ',"完成時間: ",finish_time)
                else:
                    print("不是序號的領收交易")
            else:
                print("有新的交易並且結束了")
                break
        last_finish_item_id = result[1].find('td', "tableContent refund-id").text

    else:
        print("沒有新的領收項目")
        return last_finish_item_id
    return last_finish_item_id'''

'''def get_cancel(connect,cookie_content,last_cancel_item_id,unreceive_list):#檢查買家已取消商品
    
    url = "https://www.8591.com.tw/userCenter-deal.html?do=sell&type=4"
    test_header = {"cookie": cookie_content,
                   "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.61 Safari/537.36"}
    resp = requests.get(url, headers=test_header)
    soup = BeautifulSoup(resp.text, 'html5lib')
    soup = soup.find('table','tableBodre')
    result = soup.find_all('tr')
    #print(result[1].find('td',"tableContent refund-id").text)
    if result[1].find('td',"tableContent refund-id").text != last_cancel_item_id:
        update(connect,"update account_8591 set last_cancel_item_id = \'{}\' where account = 'a123456789'".format(result[1].find('td',"tableContent refund-id").text)) #user name之後要改
        last_cancel_item_id = result[1].find('td', "tableContent refund-id").text
        for i in range(1,len(result)):
            target_item = result[i].find('td', "tableContent refund-id").text
            if target_item != last_cancel_item_id:
                if(target_item in unreceive_list):
                    del unreceive_list[unreceive_list.index(target_item)]    #從未領收清單移除
                    temp_time = result[i].find('td', "tableContent refund-new").text.strip()  #取消時間
                    finish_time = temp_time[:-5] + ' ' + temp_time[-5:]
                    insert(connect,"insert into cancel_transaction_record(item_id,product_name,total_price,buyer) select item_id,product_name,total_price,buyer from transaction_record where item_id = \'{}\'".format(target_item))
                    update(connect,"update cancel_transaction_record set finish_time = \'{}\' where item_id = \'{}\'".format(finish_time,target_item))
                    insert(connect,"insert into cancel_serial_number(item_id,item,serial,buyer) select item_id,item,serial,buyer from transmit_serial_number where item_id = \'{}\'".format(target_item))
                    update(connect,"update cancel_serial_number set finish_time = \'{}\' where item_id = \'{}\'".format(finish_time, target_item))
                    update(connect,"update transaction_record set state = 1 where item_id = \'{}\'".format(target_item))
                    print("(已取消交易)--->", "商品編號:", target_item, ' ', "取消時間: ", finish_time)   #更改未領收表格的資料改成已領收或取消
                else:
                    print("不是序號的取消交易")
            else:
                print("有新的取消交易並且結束了")
                break
        last_cancel_item_id = result[1].find('td', "tableContent refund-id").text
    else:
        print("沒有新的取消項目")
        return last_cancel_item_id
    return last_cancel_item_id'''


def default_delete_store(connect,store_id): #刪除商店
    '''刪除商店'''
    if (not (isinstance(store_id, str))):
        print("輸入型態錯誤")
        return
    store_information = select(connect,"select store_id,product_name,in_stock from store where store_id =\'%s\'"%store_id)
    #print(store_information)
    if(len(store_information) == 0):
        print("無此序號賣場")
        return;
    else:
        delete(connect,"delete from store where store_id = \'%s\'"%store_id)
        print("刪除賣場")
    if len(select(connect,"select 1 from production_name_to_serial, store where production_name_to_serial.product_name = \'%s\'&& production_name_to_serial.product_name = store.product_name"%store_information[0][1])) == 0:
        delete(connect, "delete from product_name_sell_item where product_name = \'%s\'" %store_information[0][1])
        delete(connect, "delete from production_name_to_serial where product_name = \'%s\'" %store_information[0][1])
        print("刪除title資料")
