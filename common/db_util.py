import sqlite3
from common.logger import log
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# 去上一级目录（根目录），再进 mock_server 找 db 文件
DB_PATH = os.path.join(os.path.dirname(BASE_DIR), 'mock_server', 'ecommerce.db')

def query_db(sql):
    """通用查询方法"""
    conn = sqlite3.connect(DB_PATH, timeout=5)
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        return cursor.fetchall()
    except Exception as e:
        log.error(f"查询失败: {sql}, 报错: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()

def execute_db(sql):
    """通用修改方法（增删改）"""
    conn = sqlite3.connect(DB_PATH, timeout=5)
    cursor = conn.cursor()
    try:
        cursor.execute(sql)
        conn.commit()
    except Exception as e:
        conn.rollback()
        log.error(f"执行失败: {sql}, 报错: {e}")
        raise e
    finally:
        cursor.close()
        conn.close()