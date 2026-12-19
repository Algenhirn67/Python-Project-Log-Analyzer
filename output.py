#This file is for handling user in- as well as output for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
import json
from datetime import datetime
import methode

class Output:

    def __init__(self, results, log_dir):

        #store results from analyser
        self.results = results

        #importing current working directory to save output file in
        self.log_dir = Path(log_dir)

        if self.log_dir.is_file():
            self.log_dir = self.log_dir.parent

        #save current timestamp to mark folder and files
        self.current_timestamp = datetime.now()
        #print(current_timestamp)             #2026-12-07 11:41:51.672660

        #separate date from clock time
        self.date = self.current_timestamp.strftime("%Y%m%d")
        self.clock_time = self.current_timestamp.strftime("%H-%M-%S")

        #generate filename
        self.filename = f"{self.date}_{self.clock_time}_results.txt"

        #take the current time and extract date and exact time (+modify the format)
        #self.date = current_timestamp[0:10].replace("-", "")
        #self.clock_time = current_timestamp[11:19].replace(":", "-")
    
    #output in terminal
    def output_terminal(self):

        print("Analysis Statistics from the ", self.current_timestamp.strftime("%Y-%m-%d %H:%M:%S"), ":")
        print(f"{'Category':<20}{'Amount':>10}")
        print("-" * 30)
        print(f"{'Errors':<20}{15:>10}")
        print(f"{'Warnings':<20}{23:>10}")
        print(f"{'Information':<20}{142:>10}")

    #output as a file in a specified directory
    def output_file(self):

        #use a directory given from the user to create a space where the results will be saved
        #report_dir = input("A detailed report will be created. Name a directory to save it to:/n")
        #new_folder = Path("Analysis_Reports") / date
        #new_folder.mkdir(parent=True, exist_ok=True)

        #creating new folder and adding it to current directory
        report_dir = self.log_dir / Path("Analysis_reports") / self.date #<-- check in try except if user provides path to textfile or directory
        
        try: 
            report_dir.mkdir(parents=True, exist_ok=True)

            with open(filepath_output, "w", encoding="utf-8") as file:
                
        #if user has no permission to create directory or file        
        except PermissionError:
            print("Permission denied. New report couldn't be created")

        except OSError: 

        #creating file to output statistics
        filepath_output = report_dir / self.filename 

        """with open(filepath_output, "w", encoding="utf-8") as file:   #encoding ensures that international signs are interpreted right
            json.dump(self.results, file, indent=4)"""                   #ident=4 shifts the information written in the file four characters to the right

        #analysis_file = f"{self.date}_{self.clock_time}.txt"
        print(analysis_file)

        print(self.date)
        print(self.clock_time)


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

   
    """Execution part for testing purposes"""

# Execution part for testing purposes
output = Output()

output.output_terminal()
output.output_file()

    #output_file()