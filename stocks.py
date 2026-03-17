import pymssql
import random
import time
server = "noqqaph.database.windows.net"
user = "Elias"
password = "Bill511050"
database = "free-sql-db-9073247"




INS_SQL = """
    INSERT dbo.Stocks(sid, sname,price) 
    VALUES (%s,%s,%d)
    """
    
try:
    connect = pymssql.connect(server, user, password, database)
    cursor = connect.cursor()
    
    for i in range(1,30):
        rp = random.randint(1850,1950)
        cursor.execute(INS_SQL,("2330","TCSM",rp))
        connect.commit()
        print(f'第{i}筆資料，金額{rp}') 
        if (i < 30):
            time.sleep(3)
           
        
    print("資料寫入完畢")
    cursor.close()
    connect.close()
    
except Exception as e:
    print (f'連線失敗，原因{e}')