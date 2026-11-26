create database bank_management;
use bank_management;


create table accounts(
       account_id int primary key auto_increment,
       customer_name varchar(30),
       account_type varchar(30),
       phone varchar(20),
       balance int not null check(balance>=0));
  