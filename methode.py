import LogEntry


class SSHD_Log_Entry(LogEntry):
    #should i make a host class so it knows what is in a host and i could do it that way?
    """
    TotalDifferentHosts = 0
#wat zit er in een host? IP en FailedAttempts. FailedAttempts is een integer die bijhoudt hoeveel failed attempts er zijn geweest. IP is een string die het ip-adres van de host bevat.
    def __init__(self, IP):
        self.IP = IP
        self.FailedAttempts = 0
        SSHD_Log_Entry.TotalDifferentHosts += 1
    """
        
    def __init__(self):
        self.all_host = {}

    def host(self, ip, failure):
        if failure is True:
            self.all_host[ip] = self.all_host.get(ip, 0) + 1

    def is_failure(self):

        for (log) in SSHD.values():
            self.host(log[1], log[2])
 
    def show(self):
            print(self.all_host)



entry = SSHDLogEntry()
entry.is_failure()
entry.show()


        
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