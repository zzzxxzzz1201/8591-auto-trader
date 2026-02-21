# 8591 Automated Trading Management System

A Python + MySQL automated trading management system for the 8591 virtual goods marketplace, designed specifically for MapleStory serial code transactions. The system automates store creation, transaction monitoring, serial code delivery, and inventory management, significantly reducing manual effort.

> **ROI of 5%** — By automating the entire workflow, the system reduces labor costs and human errors, improves transaction efficiency and product turnover, delivering a stable 5% return on investment.

---

## Features

- **Automatic Cookie Capture** — Uses Selenium to open a browser for manual login, then automatically captures cookies. Supports the 8591 v3 login system (`login_encrypt` / `access_token`).
- **Store Management** — Automatically create, delete, and update 8591 stores with real-time inventory sync to the database.
- **Transaction Monitoring** — Polls for new transactions and automatically retrieves serial codes from the database to send to buyers.
- **Serial Code Management** — Full lifecycle tracking of serial codes: import, allocation, delivery. Supports multi-item bundle packs.
- **Completion / Cancellation Handling** — Automatically detects buyer confirmation or cancellation and updates transaction records accordingly.

## Project Structure

```
learning.py          Main entry point (transaction monitoring loop)
cookie_manager.py    Automatic 8591 cookie capture module
mysql_api.py         Database operations + 8591 API interactions
database.sql         Database schema definition
item.txt             Serial code product list
.env                 Database connection settings
```

## Database Schema

| Table | Description |
|-------|-------------|
| `serial_name_list` | List of available serial code product names |
| `alive_serial_number` | Current active serial code inventory |
| `production_name_to_serial` | Mapping of store titles to products and pricing |
| `product_name_sell_item` | Serial code items included in each store title |
| `account_8591` | 8591 account information |
| `store` | Currently listed stores |
| `transaction_record` | Active transaction records |
| `transmit_serial_number` | Serial codes sent to buyers |
| `finish_transaction_record` | Completed (confirmed) transactions |
| `finish_serial_number` | Serial code records for completed transactions |
| `cancel_transaction_record` | Cancelled transactions |
| `cancel_serial_number` | Serial code records for cancelled transactions |

## Requirements

- Python 3.8+
- MySQL / MariaDB
- Google Chrome + ChromeDriver

### Python Packages

```
mysql-connector-python
python-dotenv
requests
beautifulsoup4
html5lib
selenium
```

## Installation & Setup

### 1. Install Dependencies

```bash
pip install mysql-connector-python python-dotenv requests beautifulsoup4 html5lib selenium
```

### 2. Create the Database

```bash
mysql -u root -p < database.sql
```

### 3. Configure `.env`

```env
mysqlIp=localhost
mysqlDatabase=a8591
mysqlAccount=root
mysqlPassword=your_password
item=item.txt
```

### 4. Import Serial Code Product List

Run the following in your Python script:

```python
mysql_api.load_serial_to_database(connect)
```

### 5. Create Account Record

```python
mysql_api.insert(connect, "insert into account_8591 (account, password) values('your_account', 'your_password')")
```

## Usage

### Test Cookie Capture

```bash
python cookie_manager.py
```

This opens Chrome and navigates to the 8591 login page. Log in manually, then return to the terminal and press Enter to capture the cookies.

### Run the Main Program

```bash
python learning.py
```

On startup, the program will:
1. Connect to the database
2. Open a browser for 8591 login
3. Capture cookies and account ID
4. Sync store information
5. Enter the transaction monitoring loop (uncomment the `while` block to enable)

### Create a Store

```python
item_list = ["[7天]超級瞬移之石", "199等級以下經驗值 2倍券 1回使用券", "高級藥水 X100"]
title = "練功組合包"
mysql_api.set_store(connect, cookie_content, title, 10, 2, item_list, server='艾麗亞', number_of_groups=1, account=account_id)
```

### Delete a Store

```python
mysql_api.delete_store(connect, cookie_content, 'store_id')
```

## Transaction Flow

```
Create Store (set_store)
        |
Buyer Places Order --> Detect New Transaction (new_transaction)
        |
Retrieve Serial Codes from DB --> Send to Chat Window (post_series)
        |
Mark as Delivered (confirm_transaction)
        |
   +----+----+
   |         |
Confirmed   Cancelled
   |         |
 Update    Reclaim serials
 records   Update records
```
