from LogFile import LogEntry


class SSHD_Log_Entry():

    def __init__(self):
        self.all_host = {}
        self.suspicious = {}
        self.total_login_attemps = 0
        self.failed_total_login_attemps = 0
        

    def host(self, LineNumber, LogEntry): #adds a list in the dic where the Ip is the key and the list contains the line numbers.
        if LogEntry.IsFailure is True and LogEntry.IP is not None:
            self.all_host.setdefault(LogEntry.IP, []).append(LineNumber)
            self.failed_total_login_attemps += 1

    def is_suspicious(self, maxTrys):
         for ip, fails in self.all_host.items():
              if len(fails) > maxTrys: #input needs to be added
                   self.suspicious[ip] = len(fails)

    def process(self, sshd_dict, maxTrys): #methode that works throigh the class
        for LineNumber, entry in sshd_dict.SSHD.items(): 
            self.host(LineNumber, entry)
            self.total_login_attemps += 1
        self.is_suspicious(maxTrys)

    def show(self):
            print(self.all_host)
            print(self.suspicious)
            print(self.total_login_attemps)