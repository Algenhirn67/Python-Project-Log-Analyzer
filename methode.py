import LogEntry


class SSHD_Log_Entry():

    def __init__(self):
        self.all_host = {}
        self.suspicious = {}
        self.total_login_attemps = 0
        

    def host(self, LogEntry):
        if LogEntry.IsFailure is True:
            self.all_host.setdefault(LogEntry.IP, []).append(LogEntry.line)

    def is_suspicious(self):
         for ip, fails in self.all_host.items():
              if fails >= "": #input
                   self.suspicious[ip] = fails

    def process(self, SSHD):
        for (log) in SSHD.values():
            self.host(log)
            self.total_login_attemps += 1
        self.is_suspicious()

    def show(self):
            print(self.all_host)
            print(self.suspicious)
            print(self.total_login_attemps)