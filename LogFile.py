
import re

class LogFile:

    def __init__(self, lTotal, file, sshd, nginx, kernel, app):
        
        LineTotal = lTotal
        File = file
        SSHD = sshd
        Ngnix = nginx
        Kernel = kernel
        App = app

    def extractFileInfo():
        

        
        return 


class LogEntry(LogFile):
    
    def __init__(self, lTotal, file, app, time, ip, host, message, fail):
        LogFile.LineTotal = lTotal
        LogFile.File = file
        App = app
        Time = time
        IP = ip
        Host = host
        Message = message
        IsFailure = fail

    def GetLineEntry(lineNr, file):

        entry = LogEntry()

        line = file.readline(lineNr)
        
        entry.AppType(line, entry)
    
    def AppType(line, entry):
        
        re.search("", line)



#sshd = {line[timestamp, host, ip, state, message]}