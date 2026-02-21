DROP DATABASE IF EXISTS test;

CREATE DATABASE test CHARACTER SET utf8;

USE test;
DROP TABLE IF EXISTS serial_name_list;
create table serial_name_list
(
	serial_name varchar(30) not NULL primary key
);

DROP TABLE IF EXISTS production_name_to_serial;
CREATE TABLE production_name_to_serial
(
  product_name VARCHAR(40) NOT NULL default '',
  price INT NOT NULL default 8591,
  number_of_groups INT NOT NULL default 1,
  PRIMARY KEY (product_name)
);
DROP TABLE IF EXISTS product_name_sell_item;
CREATE TABLE product_name_sell_item
(
  product_name VARCHAR(40) NOT NULL default '',
  item varchar(40) NOT NULL default '',
  FOREIGN KEY (product_name) REFERENCES production_name_to_serial(product_name),
  primary key(item,product_name)
);
DROP TABLE IF EXISTS account_8591;
CREATE TABLE account_8591
(
  account VARCHAR(20) NOT NULL default'',
  password VARCHAR(20) ,
  Default_account bit ,
  PRIMARY KEY (account),
  unique key(Default_account)
);
DROP TABLE IF EXISTS account_beanfun;
CREATE TABLE account_beanfun
(
  account VARCHAR(20) NOT NULL default'',
  password VARCHAR(20),
  game_account VARCHAR(50),
  PRIMARY KEY (account)
);
DROP TABLE IF EXISTS Store;
CREATE TABLE Store
(
  Publication_time timestamp NOT NULL default current_timestamp on update current_timestamp,
  store_id VARCHAR(15)NOT NULL default '',
  view INT NOT NULL default 0,
  Sales INT NOT NULL default 0,
  in_stock int unsigned default 0,
  product_name VARCHAR(40) NOT NULL default'',
  account_8591 VARCHAR(20),
  PRIMARY KEY (store_id),
  FOREIGN KEY (account_8591) REFERENCES account_8591(account),
  FOREIGN KEY( product_name) REFERENCES production_name_to_serial(product_name)
);
DROP TABLE IF EXISTS Transaction_record;
CREATE TABLE Transaction_record
(
  product_name VARCHAR(40) NOT NULL default'',
  item_id VARCHAR(15) NOT NULL default'',
  buyer INT ,
  total_price INT ,
  finish_time timestamp NOT NULL default current_timestamp,
  PRIMARY KEY (item_id),
  FOREIGN KEY( product_name) REFERENCES production_name_to_serial(product_name)
);
DROP TABLE IF EXISTS finish_Transaction_record;
CREATE TABLE finish_Transaction_record
(
  item_id VARCHAR(15) NOT NULL DEFAULT '',
  product_name VARCHAR(40) NOT NULL default'',
  total_price INT NOT NULL default 0,
  buyer INT ,
  finish_time timestamp NOT NULL default current_timestamp,
  PRIMARY KEY (item_id)
);
DROP TABLE IF EXISTS finish_serial_number;
CREATE TABLE finish_serial_number
(
  serial CHAR(20) NOT NULL DEFAULT '',
  buyer INT,
  finish_time timestamp NOT NULL default current_timestamp,
  item VARCHAR(30),
  item_id VARCHAR(15) NOT NULL DEFAULT '',
  PRIMARY KEY (serial),
  FOREIGN KEY (item_id) REFERENCES finish_Transaction_record(item_id)
);
DROP TABLE IF EXISTS cancel_Transaction_record;
CREATE TABLE cancel_Transaction_record
(
  item_id VARCHAR(15) NOT NULL DEFAULT '',
  product_name VARCHAR(40) NOT NULL default'',
  total_price INT NOT NULL default 0,
  buyer INT ,
  finish_time timestamp NOT NULL default current_timestamp,
  PRIMARY KEY (item_id)
);
DROP TABLE IF EXISTS alive_serial_number;
CREATE TABLE alive_serial_number
(
  item VARCHAR(30),
  serial CHAR(20) NOT NULL ,
  deadline timestamp NOT NULL default '2022-10-10 00:00:00',
  be_used bit(2) NOT NULL DEFAULT 0, #此序號有被放入賣場是1沒有是0
  item_id varchar(15), 
  PRIMARY KEY (serial),
  FOREIGN KEY (item_id) REFERENCES finish_Transaction_record(item_id) ON DELETE CASCADE on update cascade,
  FOREIGN KEY (item_id) REFERENCES cancel_Transaction_record(item_id) ON DELETE CASCADE ON UPDATE cascade,
  FOREIGN KEY (item_id) REFERENCES Transaction_record(item_id) ON DELETE CASCADE ON UPDATE cascade
);
DROP TABLE IF EXISTS transmit_serial_number;
CREATE TABLE transmit_serial_number
(
  serial CHAR(20) NOT NULL,
  item_id VARCHAR(15) NOT NULL,
  item VARCHAR(30),
  Buyer INT,
  transit_time timestamp NOT NULL default current_timestamp,   #這有可能是transmit的時間或是取消交易的時間                                       
  PRIMARY KEY (serial),
  FOREIGN KEY (item_id) REFERENCES transaction_record(item_id)
);

DROP TABLE IF EXISTS cancel_serial_number;
CREATE TABLE cancel_serial_number
(
  serial CHAR(20) NOT NULL,
  item_id VARCHAR(15) NOT NULL,
  item VARCHAR(30),
  Buyer INT,
  transit_time timestamp NOT NULL default current_timestamp,   #這有可能是transmit的時間或是取消交易的時間
  PRIMARY KEY (serial),
  FOREIGN KEY (item_id) REFERENCES cancel_transaction_record(item_id)
);