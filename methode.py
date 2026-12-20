import LogEntry


class SSHD_Log_Entry(max_try_pass):

    def __init__(self):
        self.all_host = {}
        self.suspicious = {}
        self.total_login_attemps = 0
        

    def host(self, LineNumber, LogEntry):
        if LogEntry.IsFailure is True:
            self.all_host.setdefault(LogEntry.IP, []).append(LineNumber)

    def is_suspicious(self):
         for ip, fails in self.all_host.items():
              if len(fails) >= max_try_pass:
                   self.suspicious[ip] = "Is suscipious"

    def process(self, SSHD):
        for LineNumber, entry in SSHD.items():
            self.host(LineNumber, entry)
            self.total_login_attemps += 1
        self.is_suspicious()

    def show(self):
            print(self.all_host)
            print(self.suspicious)
            print(self.total_login_attemps)