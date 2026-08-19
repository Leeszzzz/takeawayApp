import pymysql
from pymysql.cursors import DictCursor

def get_db():
    return pymysql.connect(
        host='localhost',
        port=3306,
        user='root',
        password='123123123',
        database='takeaway_db',
        cursorclass=DictCursor
    )