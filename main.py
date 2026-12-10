# Author: Jake Underwood
# Program: Leak Test Data Analyzer
# Description: Provides the user interface for entering,
# viewing, and analyzing leak test results.
#Create menu, input validation, stat calcs, and matplotlib graph

from models import LeakTestResult
from db import CreateConnection, CloseConnection
from db import SaveTestResult, LoadTestResults
import matplotlib.pyplot as plt


#Collect and validate user input before saving result
def AddTestResult(conn):
#Make sure serial number is not empty
    while True:
        SerialNumber = input("Enter serial number: ").strip()

        if SerialNumber !="":
            break
        print("Serial number cannot be empty.")

#Make sure leak rate is valid number 
    while True:
        try:
            LeakRate = float(input("Enter leak rate: "))
            break
        except ValueError:
            print("Invalid Leak Rate. Please enter a number.")

#Make sure test result is PASS or FAIL  
    while True:
        TestResult = input("Enter Pass or Fail: ").strip().upper()

        if TestResult in ["PASS", "FAIL"]:
            break
        
        print("Invalid Result. Enter PASS or FAIL.")

#Create test result object and save to database
    Result = LeakTestResult(SerialNumber, LeakRate, TestResult)
    SaveTestResult(conn, Result)

    print("Test result saved successfully.")

#Retrieve and display all saved test results
def ViewTestResults(conn):
    ResultList = LoadTestResults(conn)

    for Result in ResultList:
        print(Result)
        print("---------------")

#Calculate total tests, passed tests, failed tests, and pass percentage
def CalcStats(ResultList):
    TotalTests = len(ResultList)
    PassedTests = 0
    FailedTests = 0

#Count number of passed and failed tests
    for Result in ResultList:
        if Result.TestResult.upper() == "PASS":
            PassedTests +=1
        elif Result.TestResult.upper() == "FAIL":
            FailedTests +=1

#Prevent divison by zero - make sure non zero
    if TotalTests > 0:
        PassPercentage = (PassedTests / TotalTests)*100
    else:
        PassPercentage = 0
    return TotalTests,PassedTests, FailedTests, PassPercentage

#Get test results, calculate stats, and display results
def DisplayStats(conn):
    ResultList = LoadTestResults(conn)

    Total, Passed, Failed, Percentage = CalcStats(ResultList)

    print("\n---Test Statistics---")
    print(f"Total Tests: {Total}")
    print(f"Passed Tests: {Passed}")
    print(f"Failed Tests: {Failed}")
    print(f"Pass Percentage: {Percentage:.2f}%")
    DisplayGraph(Passed, Failed)

#Create bar graph using matplotlib. Show passed and failed tests
def DisplayGraph(Passed, Failed):
    Labels = ["PASS", "FAIL"]
    counts = [Passed, Failed]

    plt.bar(Labels, counts, color=["green","red"])
    plt.title("Leak Test Results")
    plt.ylabel("Number of Tests")
    plt.show()

#Establish database connection and display main menu
def MainMenu():
    conn = CreateConnection()

    if conn is None:
        return
    while True:
        print("\n--- Leak Test Data Analyzer ---")
        print("1. Add Test Result")
        print("2. View Test Results")
        print("3. Display Test Statistics")
        print("4. Exit")

        Choice = input("Enter your choice: ").strip()

        if Choice == "1":
            AddTestResult(conn)

        elif Choice == "2":
            ViewTestResults(conn)

        elif Choice == "3":
            DisplayStats(conn)

        elif Choice == "4":
            CloseConnection(conn)
            break
        else:
            print("Invalid selection. Please try again.")

#Start program when this file is executed directly
if __name__ == "__main__":
    MainMenu()
        
