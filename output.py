#This file is for handling user in- as well as output for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
import json
from datetime import datetime


class Output:

    def __init__(self):

        #save current timestamp to mark folder and files
        current_timestamp = str(datetime.now())
        print(current_timestamp)             #2026-12-07 11:41:51.672660

        #take the current time and extract date and exact time (+modify the format)
        self.date = current_timestamp[0:10].replace("-", "")
        self.clock_time = current_timestamp[11:19].replace(":", "-")

    #output as a file in a specified directory
    def output_file(self):



        #use a directory given from the user to create a space where the results will be saved
        #report_dir = input("A detailed report will be created. Name a directory to save it to:/n")
        #new_folder = Path("Analysis_Reports") / date
        #new_folder.mkdir(parent=True, exist_ok=True)

        analysis_file = f"{date}_{clock_time}.txt"
        print(analysis_file)

        print(date)
        print(clock_time)


    """     FOR TESTING PURPOSES ONLY ---> HARDCODED     """

    """
    #output as a file: https://www.geeksforgeeks.org/python/write-a-dictionary-to-a-file-in-python/

    # with open('Results.txt', 'w') as f:
    #    json.dump(dictionary_with_results, f)

        dictionary_with_results = {"Name": "Peter", "Age": "34"}

        with open('Results.txt', 'w') as f:
            json.dump(dictionary_with_results, f)
        print(Path("Results.txt").resolve())
         
    """

    #output in terminal
    def output_terminal(self):

        print("Statistics:\n")
        print(f"{'Category':<20}{'Amount':>10}")
        print("-" * 30)
        print(f"{'Errors':<20}{15:>10}")
        print(f"{'Warnings':<20}{23:>10}")
        print(f"{'Information':<20}{142:>10}")

    """Execution part for testing purposes"""

    output_terminal()
    #output_file()