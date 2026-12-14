#This file is for handling user input for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
#from jaspers_part import dictionary_with_results
import os
import json

# function user_input is supposed to handle the input which is used to fetch the Sys-log file  
# as well as the customized limit for one threshhold
def user_input():   
    print("Log Analyzer") 
        
    for i in range(5):  #if the user gets the input wrong 5 times, the program will quit

        try:
            log_dir = input("Please enter the path where the Textfile is located: ")
            log_dir.stripr("\")
            #filename = "LogAnalyzer_Syslog.txt" <-- HARDCODED
            #filepath = Path(log_dir) / filename #directory and filename are combined into filepath
            if 
        
        except: 
            #importet from stack overflow
            for root, dirs, files in os.walk("/log_dir"):
                for file in files:
                    if file.endswith(".txt"):
                        print(os.path.join(root, file))

            if filepath.is_file():
                print("File found") #just to check
                break

            else: 
                print("File not found.")
                continue
    else:
        print("Seems like theres a problem, check your filepath again")
        return 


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

        
