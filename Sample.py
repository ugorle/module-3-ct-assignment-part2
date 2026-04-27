"""
Creating Python Programs: Module 3 & Part 2

Many people keep time using a 24-hour clock (11 is 11am and 23 is 11pm, 0 is midnight). 
If it is currently 13 and you set your alarm to go off in 50 hours, it will be 15 (3pm). 
Write a Python program to solve the general version of the above problem. 
Ask the user for the time now (in hours) and then ask for the number of hours to wait for the alarm. 
Your program should output what the time will be on a 24-hour clock when the alarm goes off.

"""
import sys 
try:
    # Get user inputs
    current_hour = int(input("Enter the current hour (0-23): "))
    # Validate input
    if current_hour < 0 or current_hour > 23:
        print("Error: Please enter current hours between 0 to 23 only")
        sys.exit()
    wait_hours = int(input("Enter the number of hours to wait: "))

    # Calculate the future time using modulo 24
    # This wraps the time back around if it exceeds 23
    alarm_time = (current_hour + wait_hours) % 24
    # Display the result
    print(f"The alarm will go off at: {alarm_time}")

except ValueError:
    print("Error: Please enter whole numbers for the hours.")