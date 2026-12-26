#This file is for handling user in- as well as output for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

import textwrap
from pathlib import Path
from datetime import datetime
from methode import SSHD_Log_Entry


class Output:

    def __init__(self, results, log_dir, total_lines, maxTrys):

        #store results from analyser
        self.results = results
        self.total_lines = total_lines
        self.maxTrys = maxTrys 

        #importing current working directory to save output file in
        self.log_dir = Path(log_dir)

        if self.log_dir.is_file():
            self.log_dir = self.log_dir.parent

        #save current timestamp to mark folder and files
        self.current_timestamp = datetime.now()
        #print(current_timestamp)   #2026-12-07 11:41:51.672660

        #separate date from clock time
        self.date = self.current_timestamp.strftime("%Y%m%d")
        self.clock_time = self.current_timestamp.strftime("%H-%M-%S")

        #generate filename
        self.filename = f"{self.date}_{self.clock_time}_results.txt"

    def general_infos(self, file=None):

        print(f"\n{'Category':<49}|{'Amount':>10}", file=file)
        print(f"{'-' * 49:<49}|{'-' * 10:>10}", file=file)
        print(f"{'|':>50}", file=file)

        print(f"{'Total lines analysed':<49}|{self.total_lines:>10}", file=file)
        print(f"{'Total lines containing IP address (SSHD only)':<49}|{self.results.total_login_attemps:>10}", file=file)
        print(f"{'Total failed login attempts':<49}|{self.results.failed_total_login_attemps:>10}", file=file) #amount of failed login attempts = self.result.values()
        print(f"{'Unique IPs occured':<49}|{len(self.results.all_host):>10}", file=file) #count number of key-value pairs
        print(f"{'Number of suspicious IPs':<49}|{len(self.results.suspicious):>10}", file=file)
    
    #output in terminal
    def output_terminal(self):

        print("\n\nAnalysis Statistics from the ", self.current_timestamp.strftime("%Y-%m-%d %H:%M:%S"), ":")

        self.general_infos()      

        print("\nSuspicious IPs:")
        print("-" * 60)
        if self.results.suspicious:
            for host in self.results.suspicious.keys():
                print(host)
        else:
                print("No suspicious IPs detected.")

    #output as a file in a specified directory
    def output_file(self):

        #creating new folder and adding it to current directory
        report_dir = self.log_dir / Path("Analysis_reports") / self.date #<-- check in try except if user provides path to textfile or directory
        
        #creating file to output statistics
        filepath_output = report_dir / self.filename 
        
        try: 
            report_dir.mkdir(parents=True, exist_ok=True)

            with open(filepath_output, "w", encoding="utf-8") as file:

                file.write(f"{'LOG ANALYSIS REPORT':^60}\n")
                file.write("=" * 60 + "\n")
                file.write(f"Date: {self.date}\n")
                file.write(f"Time: {self.clock_time}\n\n")

                file.write("=" * 21 + "General Statistics" + "=" * 21 + "\n")

                self.general_infos(file)

                file.write("\n" + "=" * 19 + "Detailed IP Statistics" + "=" * 19 + "\n")

                file.write(f"\n{'IP Address':<30}{'Failed attempts':>30}\n")
                file.write("-" * 60 + "\n")

                for host, amount in self.results.all_host.items():
                    if host == host in self.results.suspicious.keys():
                        file.write(f"{host:<30}{len(amount):>30} <-- suspicious!\n")
                    else:
                        file.write(f"{host:<30}{len(amount):>30}\n")

                if self.results.suspicious:
                    explanation = f"IP addresses marked with the flag 'suspicious' exceeded the threshold of {self.maxTrys} failed login attempts."
                    
                    file.write("\n" + textwrap.fill(explanation, width=60) + "\n")
                
                file.write("=" * 60 + "\n")

        #if user has no permission to create directory or file
        except PermissionError:
            print("\n\nPermission denied. New report couldn't be created")

        except OSError:
            print("\n\nError while creating the report.")

        else:
            print(f"\n\nThe error report was successfully saved to:\n{filepath_output}\n")

        print("-" * 61)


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

#Execution part for testing purposes
#output = Output()

#output.output_terminal()
#output.output_file()

    #output_file()