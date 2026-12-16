#This file is for handling user input for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09

from pathlib import Path
import os
import json

class UserInput():

    # function input_file() is supposed to check if filepath contains logfile
    def input_filepath():   
            
        for i in range(5):  #if the user gets the input wrong 5 times, the program will quit

            log_dir = input("Please enter the path where the Textfile is located: ")
            filepath = Path(log_dir)
            
            while(True):

                #checks if filepath contains textfile
                if filepath.is_file() and filepath.suffix.lower() == ".txt":
                    print("Given path contains textfile.")
                    return filepath

                #if the given filepath doesn't contain a file, the code will search for .txt files within directory
                elif filepath.is_dir():
                    print("Directory doesn't contain textfile in path yet.")

                    try: 
                        textfiles = list(filepath.glob("*.txt"))

                    except PermissionError:
                        print("Permission to access this directory was denied.")
                        break

                    except OSError:
                        print("Error found while accessing directory.")
                        break

                    #if no textfiles are found, the user has to enter directory again
                    if len(textfiles) == 0:
                        print("No textfiles found in this directory.")
                        break

                    #if only one textfile is found in the directory continue the while loop to use filepath-check
                    elif len(textfiles) == 1:
                        filename = textfiles[0].name
                        print("One textfile was found:", filename)
                        filepath = filepath / filename
                        continue

                    #if there is more than one textfile, user has to specify which file should be reviewed
                    else:
                        filename = input('Multiple textfiles found.\n Please insert name of textfile with ".txt" at the end: ')
                        temp_filepath = filepath / filename

                        #check wheter filename is actually a file
                        if temp_filepath.is_file() and temp_filepath.suffix.lower() == ".txt":
                            filepath = temp_filepath
                            return filepath
                        
                        #if given filename doesn't match any files in directory go back to for-loop
                        else:
                            print("Invalid filename.")
                            break

                #if given filepath isn't a working directory, go back to for-loop
                else:
                    print("Invalid filepath or file type.")
                    break

        #if for-loop ran for 5 times: end program
        else:
            print("Seems like theres a problem, check your filepath again")
            return None


    def input_rule(): 

        while(1):   #while loop for rule customization

            for i in range(5):

                try:

                    max_try_pass = int(input("Maximum amount of times a user is allowed to type in a wrong password, should be above Zero: "))

                except ValueError:
                    print("Please enter an integer.")
                    continue

                except:
                    if max_try_pass <= 0:
                        print("Invalid input. The number should be above Zero.")
                        continue
                else:
                    break

            #set a default value for maximum amount of tries    
            else:   
                max_try_pass = 5
                print("Thank you for nothing. Maximum tries was set to a default of 5")
            
            break

        return max_try_pass


    """Execution part for testing purposes"""


if __name__ == "__main__":

    filepath = UserInput.input_filepath()

    print(f"Returned filepath: {filepath}")
    print(f"Data type: {type(filepath)}")

        
