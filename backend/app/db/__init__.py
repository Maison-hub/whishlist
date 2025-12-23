import mysql.connector
from mysql.connector import pooling
import os
from dotenv import load_dotenv

load_dotenv()

# Connection pool configuration
connection_pool = None

def init_db():
    """Initialize database connection pool"""
    global connection_pool
    
    connection_pool = pooling.MySQLConnectionPool(
        pool_name="flask_pool",
        pool_size=5,
        pool_reset_session=True,
        host=os.getenv('DB_HOST', 'db'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'root'),
        database=os.getenv('DB_NAME', 'wishlist'),
        autocommit=True
    )

def get_connection():
    """Get a connection from the pool"""
    if connection_pool is None:
        init_db()
    return connection_pool.get_connection()

def close_connection(connection):
    """Close a connection"""
    if connection and connection.is_connected():
        connection.close()

def execute_query(sql, params=None, fetch=False):
    """
    Execute a query and optionally fetch results
    
    Args:
        sql: SQL query string
        params: Query parameters (tuple or dict)
        fetch: If True, return results; if False, return affected rows
    
    Returns:
        Query results or affected rows count
    """
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        
        if fetch:
            return cursor.fetchall()
        else:
            return cursor.rowcount
    finally:
        cursor.close()
        close_connection(connection)

def execute_single(sql, params=None):
    """Execute a query and return a single row"""
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        return cursor.fetchone()
    finally:
        cursor.close()
        close_connection(connection)

def execute_insert(sql, params=None):
    """Execute an INSERT query and return the last inserted ID"""
    connection = get_connection()
    cursor = connection.cursor()
    
    try:
        if params:
            cursor.execute(sql, params)
        else:
            cursor.execute(sql)
        return cursor.lastrowid
    finally:
        cursor.close()
        close_connection(connection)
