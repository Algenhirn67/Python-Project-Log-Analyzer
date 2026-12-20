#This file is for handling user in- as well as output for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
from datetime import datetime
import methode


class Output:

    def __init__(self, results, log_dir, total_lines):

        #store results from analyser
        self.results = results
        self.total_lines = total_lines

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
        print(f"{'Category':<35}{'Amount':>10}")
        print("-" * 45)

        print(f"{'Total lines analysed':<35}{self.total_lines:>10}")
        print(f"{'Hosts affected':<35}{len(self.results):>10}") #count number of key-value pairs
        print(f"{'Total failed login attempts':<35}{sum(self.results.values()):>10}") #amount of failed login attempts = self.result.values()

    #output as a file in a specified directory
    def output_file(self):

        #creating new folder and adding it to current directory
        report_dir = self.log_dir / Path("Analysis_reports") / self.date #<-- check in try except if user provides path to textfile or directory
        
        #creating file to output statistics
        filepath_output = report_dir / self.filename 
        
        try: 
            report_dir.mkdir(parents=True, exist_ok=True)

            with open(filepath_output, "w", encoding="utf-8") as file:

                file.write("LOG ANALYSIS REPORT\n")
                file.write("=" * 50 + "\n")
                file.write(f"Date: {self.date}\n")
                file.write(f"Time: {self.clock_time}\n\n")

                file.write("General Statistics\n")
                file.write("-" * 50 + "\n")
                file.write(f"Total failed logins: {sum(self.results.values())}\n")
                file.write(f"Number of hosts affected: {len(self.results)}\n\n")

                file.write("Detailed Host Statistics\n")
                file.write("-" * 50 + "\n")

                file.write(f"{'IP Address':<30}{'Failed attempts':>20}\n")

                for host, amount in self.results.items():
                    file.write(f"{host:<30}{amount:>20}\n")

                file.write("=" * 50 + "\n")

        #if user has no permission to create directory or file
        except PermissionError:
            print("Permission denied. New report couldn't be created")

        except OSError:
            print("Error while creating the report.")

        else:
            print(f"Report successfully saved to:\n{filepath_output}")
                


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
output = Output(results, log_dir, total_lines)

output.output_terminal()
output.output_file()

    #output_file()