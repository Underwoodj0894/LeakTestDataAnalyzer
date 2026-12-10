# Author: Jake Underwood
# Program: Leak Test Data Analyzer
# Description: Handles database connections and test result storage.

import sqlite3
from sqlite3 import Error
from models import LeakTestResult


#Define database filename
DBFile = "Final.db"


# Connect to the database
#Create the table if one doesn't exist
def CreateConnection():
    try:
        conn = sqlite3.connect(DBFile)

        CreateTableSQL = """
        CREATE TABLE IF NOT EXISTS TestResults (
            TestID INTEGER PRIMARY KEY AUTOINCREMENT,
            SerialNumber TEXT NOT NULL,
            LeakRate REAL NOT NULL,
            TestResult TEXT NOT NULL
        );
        """

        cursor = conn.cursor()
        cursor.execute(CreateTableSQL)
        conn.commit()

        print("Database connected successfully.")
        return conn

    except Error as e:
        print (f"Database connection failed: {e}")
        return None

#Close active database connection
def CloseConnection(conn):
    if conn:
        conn.close()
        print("Database connection closed.")

        
#Insert a new test result into database
def SaveTestResult(conn, Result):
    cursor = conn.cursor()

    InsertSQL = """
    INSERT INTO TestResults (SerialNumber, LeakRate, TestResult)
    VALUES (?,?,?)
    """

    cursor.execute(InsertSQL, (Result.SerialNumber, Result.LeakRate, Result.TestResult))
    conn.commit()

    
#Retrieve all saved records from database
def LoadTestResults(conn):
    cursor = conn.cursor()

    SelectSQL = """
    SELECT SerialNumber, LeakRate, TestResult
    FROM TestResults
    """

    cursor.execute(SelectSQL)
    Rows = cursor.fetchall()
    
#Create empty list for storing rest result objects
    ResultList = []

    
#Convert database row into test result object, append to list
    for Row in Rows:
        Result = LeakTestResult(Row[0], Row[1], Row[2])
        ResultList.append(Result)

    return ResultList
