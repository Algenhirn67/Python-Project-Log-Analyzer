#This file is for handling user in- as well as output for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
#from jaspers_part import dictionary_with_results
import json

# function user_input is supposed to handle the input which is used to fetch the Sys-log file  
# as well as the customized limit for one threshhold
def user_input():   
    print("Log Analyzer") 

    while(1):   #while will ask user for correct directory where syslog file, which is supposed to be analysed, is located
        
        for i in range(5):  #if the user gets the input wrong 5 times, the program will quit
           
            log_dir = input("Please where the Textfile LogAnalyer_Syslog.txt is located: ")
            filename = "LogAnalyzer_Syslog.txt"

            filepath = Path(log_dir) / filename #directory and filename are combined into filepath

            if filepath.is_file():
                print("File found") #just to check
                break

            else: 
                print("File not found.")
                continue
        else:
            print("Seems like theres a problem, check your filepath again")
            return 

        break

    while(1):   #while loop for rule customization

        for i in range(5):

            max_try_pass = int(input("Maximum amount of times a user is allowed to type in a wrong password: "))

            if type(max_try_pass) != int:
                print("Please enter a digit.")
                continue
            else:
                break
        else:   #set a default value for maximum amount of tries
            max_try_pass = 5
            print("Thank you for nothing. Maximum tries was set to a default of 5")
            break

        break

"""Execution part for testing purposes"""

user_input()

        
