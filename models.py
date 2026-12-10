#Author: Jake Underwood
#Program: Leak Test Data Analyzer
#Description: Defines the leak test result class.

class LeakTestResult:
    """Represents an individual leak test result."""

    
# Initialize the test result object with the supplied test data
    def __init__(self, SerialNumber, LeakRate, TestResult):

        self.SerialNumber = SerialNumber
        self.LeakRate = float(LeakRate)
        self.TestResult = TestResult

        
#Format the test result for display
#Display leak rate in scientific notation
    def __str__(self):
        return (
            f"Serial Number: {self.SerialNumber}\n"
            f"Leak Rate: {self.LeakRate:.2e}\n"
            f"Test Result: {self.TestResult}"
        )
