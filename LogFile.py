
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
    
    #all varibles are type string
    def __init__(self, line, app, time, ip, target, message, fail):
        self.Line = line
        self.App = app
        self.Time = time
        self.IP = ip
        self.Target = target
        self.Message = message
        self.IsFailure = fail

    #Creates LogEntry object, reads a line and sends both to AppType method
    def GetLineEntry(lineNr, file):

        entry = LogEntry()

        entry.line = file.readline(lineNr)
        
        entry.AppType(lineNr, file)
    
    #Determines the App Type and calls the fitting method of either LogFile or LogEntry
    def AppType(self, lineNr, file):
        
        #searches for sshd, ngnix, kernel or app and ignores case sensitivity
        #writes only lowercase string in app
        app = ((re.search("(sshd|ngnix)|(kernel|app)", self.Line, re.I)).group()).lower()

        self.App = app

        #untested! verification needed
        match app:
            case "sshd":
                self.SSHD() 
                file.SSHD[str(lineNr)] = self
                
            case "ngnix":
                self.Ngnix()
                file.Ngnix[str(lineNr)] = self

            case "kernel":
                self.Kernel()
                file.Kernel[str(lineNr)] = self

            case "app":
                self.App()
                file.App[str(lineNr)] = self
    
    #determines and saves all values of SSHD entrys
    def SSHD(self):
        
        self.findTimestamp()
        self.findMessage()
        self.IP = self.findIPAdresses()

        #is there a better way, that doesn't rely on the position?
        FailOrPass = (re.search("Failed|Accepted", self.Line, re.I)).group()

        if FailOrPass.lower is "failed":
            self.IsFailure = "True"

        elif FailOrPass.lower is "accepted":
            self.IsFailure = "False"

        else:
            self.IsFailure = "Undefined"

        self.Target = re.search("^for$from", self.Line)