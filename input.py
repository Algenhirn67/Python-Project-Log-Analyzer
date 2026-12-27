#This file is for handling user input for the loganalyzer project
#author: Lara Krafft
#first version: 26/11/2026, 13:09
#latest version: 17/12/2026, 23:26

from pathlib import Path


class UserInput():

    # function input_file() is supposed to check if filepath contains logfile
    @staticmethod
    def input_filepath():   

        #if the user gets the input wrong 5 times, the program will quit    
        for i in range(5):  

            log_dir = input("Please enter the path where the Textfile is located: ")
            filepath = Path(log_dir)
            
            while(True):

                #Check if the given filepath exists
                try:
                    if not filepath.exists():
                        raise FileNotFoundError

                except FileNotFoundError:
                    print("The given filepath does not exist.")
                    break

                #checks if filepath contains textfile
                if filepath.is_file() and filepath.suffix.lower() == ".txt":
                    print("Given path contains textfile.")

                    #checks: can file be accessed?
                    try:
                        with open(filepath, "r", encoding="utf-8") as f: 
                            f.read(1)

                    except PermissionError:
                        print("Permission was denied. File is not readable.")
                        break 

                    except UnicodeDecodeError:
                        print("There's a problem with the continents of the file.")
                        break

                    except OSError:
                        print("Error found while accessing directory.")
                        break

                    else: 
                        return filepath

                #if the given filepath doesn't contain a file, the code will search for .txt files within directory
                elif filepath.is_dir():
                    print("Directory doesn't contain textfile in path yet.")

                    #searches for files ending with .txt and creates a list of them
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
                        print("Multiple textfiles found.")

                        #print all textfiles in terminal
                        for file in textfiles:
                            print(file.name)

                        #let user select correct file
                        filename = input('Please insert name of textfile with ".txt" at the end: ')
                        temp_filepath = filepath / filename

                        #check wheter filename is actually a file
                        if temp_filepath.is_file() and temp_filepath.suffix.lower() == ".txt":
                            filepath = temp_filepath
                            continue #we jump back to the start of the while loop to check if file is readable
                        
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


    #method for rule customization
    @staticmethod
    def input_rule(): 

        #if user doesn't input valid threshold five times, default of max_amount_trys = 5 is set
        for i in range(5):

            #rule for password input (concearning sshd)
            try:
                max_try_pass = int(input("Maximum amount of times a user is allowed to type in a wrong password, should be above Zero: "))

            #raised if user inputs anything apart from an integer
            except ValueError:
                print("Please enter an integer.")
                continue

            #raised if integer was zero or below
            if max_try_pass <= 0:
                print("Invalid input. The number should be above Zero.")
                continue

            else:
                break

        #set a default value for maximum amount of tries    
        else:   
            max_try_pass = 5
            print("Thank you for nothing. Maximum tries was set to a default of 5")

        return max_try_pass

        
