
def main():
    
    file = LogFile()

import re

class LogFile:

    def __init__(self, lTotal, file, sshd, nginx, kernel, app):
        self.LineTotal = lTotal
        self.File = file
        self.SSHD = sshd
        self.Ngnix = nginx
        self.Kernel = kernel
        self.App = app

    def extractFileInfo():
        

        
        return 


class LogEntry(LogFile):
    
    def __init__(self, app, time, ip, host, message, fail):
        self.App = app
        self.Time = time
        self.IP = ip
        self.Host = host
        self.Message = message
        self.IsFailure = fail

    #Creates LogEntry object, reads a line and sends both to AppType method
    def GetLineEntry(lineNr, file):

        entry = LogEntry()

        line = file.readline(lineNr)
        
        entry.AppType(line, lineNr,file)
    
    #Determines the App Type and calls the fitting method of either LogFile or LogEntry
    def AppType(self, line,lineNr, file):
        
        #searches for sshd, ngnix, kernel or app and ignores case sensitivity
        #writes only lowercase string in app
        app = ((re.search("(sshd|ngnix)|(kernel|app)", line, re.I)).group()).lower()

        self.App = app

        #untested! verification needed
        match app:
            case "sshd":
                self.SSHD(line) 
                file.SSHD[str(lineNr)] = self
                
            case "ngnix":
                self.Ngnix(line)
                file.Ngnix[str(lineNr)] = self

            case "kernel":
                self.Kernel(line)
                file.Kernel[str(lineNr)] = self

            case "app":
                self.App(line)
                file.App[str(lineNr)] = self

    def SSHD(self,line):
        
        self.findTimestamp(line)
                
#sshd = {line[timestamp, host, ip, state, message]}