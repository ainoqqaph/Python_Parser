import numpy as np
import pymssql
import requests
from bs4 import BeautifulSoup
"""
url='https://www.cnyes.com/twstock/2330'
headers={"User-Agent": "Mozilla/5.0"}
res = requests.get (url, headers=headers)
soup = BeautifulSoup(res.text,"html.parser")
"""
"""
CREATE TABLE [dbo].[NewTable] (
    [Id]    INT             IDENTITY (1, 1) NOT NULL,
    [sid]   CHAR (4)        NOT NULL,
    [sname] BINARY (30)     NOT NULL,
    [price] DECIMAL (16, 2) NOT NULL,
    [date]  DATETIME        CONSTRAINT [DEFAULT_NewTable_date] DEFAULT (getdate()) NOT NULL,
    CONSTRAINT [PK_NewTable] PRIMARY KEY CLUSTERED ([Id] ASC)
);
"""

server = "noqqaph.database.windows.net"
user = "Elias"
password = "Bill511050"
database = "free-sql-db-9073247"


connect = pymssql.connect(server, user, password, database)
print("db登入成功")

Cursor = connect.cursor()
print("取得Cursor成功")

Cursor.execute("select * from Stocks")
print("選取Table成功")

record = Cursor.fetchall()

rec_count = len(record)

print(f"(總共取得{rec_count}筆資料)")

Cursor.close()
connect.close()