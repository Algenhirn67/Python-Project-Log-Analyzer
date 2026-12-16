from LogFile import LogEntry
from methode import log


class sshd_log_entry(LogEntry):
    
    def Log_Entry(self, line):
        all_host = {}

        for entry in line:
            IsFailure = ((log.SSHD).IsFailure)

            if IsFailure is True:
                host = ((log.SSHD).IP)

                if host not in all_host:
                    all_host[host] = 0

                if host in all_host:
                    all_host[host] = all_host[host] + 1

            else:
                None
                
                return all_host


        
"""
#goes through the sshd_log list and counts the number of failed login attempts per host
    def sshd_log_entry(sshd_log): 
        all_host = {}
        for entry in sshd_log:
            is_failure = entry["is_failure"]
            if is_failure is True:
                host = entry["host"]
                if host not in all_host:
                    all_host[host] = 0
                if host in all_host:
                    all_host[host] = all_host[host] + 1
            else:
                None
        #checks suppicious behavior based on user input
        suspicious = int(input("How many failed login attempts do you consider suspicious? "))
        for host in all_host:
            if all_host[host] > suspicious:
                print(f"Suspicious behavior detected on host {host}: {all_host[host]} failed login attempts.")
        return all_host


    print(sshd_log_entry(sshd_log))
    total_accepted = len(sshd_log) - sum(sshd_log_entry(sshd_log).values())
    print(f"Total accepted login attempts: {total_accepted}")
"""
#(log.SSHD[1]).Timestamp
#import methode at the start og the document.