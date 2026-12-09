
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
        self.AppType = app
        self.Time = time
        self.IP = ip
        self.Target = target
        self.Message = message
        self.IsFailure = fail

    #Creates LogEntry object, reads a line and sends both to AppType method
    def GetLineEntry(lineNr, file):

        entry = LogEntry()

        entry.line = file.readline(lineNr)
        
        entry.findAppType(lineNr, file)
    
    #Determines the App Type and calls the fitting method of either LogFile or LogEntry
    def findAppType(self, lineNr, file):
        
        #searches for sshd, ngnix, kernel or app and ignores case sensitivity
        #writes only lowercase string in app
        appType = ((re.search("(sshd|ngnix)|(kernel|app)", self.Line, re.I)).group()).lower()

        self.AppType = appType

        #untested! verification needed
        match appType:
            case "sshd":
                self.SSHD() 
                file.SSHD[str(lineNr)] = self
                
            case "ngnix":
                self.Nginx()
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
        self.IP = (self.findIPAdresses())[0]

        #is there a better way, that doesn't rely on the position?
        FailOrPass = (re.search("Failed|Accepted", self.Line, re.I)).group()

        if FailOrPass.lower is "failed":
            self.IsFailure = "True"

        elif FailOrPass.lower is "accepted":
            self.IsFailure = "False"

        else:
            self.IsFailure = "Undefined"

        self.Target = (re.search("for (.*?) from", self.Line), re.I).group(1)
        
        self.IsObjectValid

    def Nginx(self):

        self.findTimestamp()
        #missing code

    def Kernel(self):

        self.findTimestamp()
        #missing code

    def App(self):

        self.findTimestamp()
        #missing code

    def findTimestamp(self):

        self.Time = (re.search("[a-zA-Z]{3}\s+[0-9]{1,2}\s+[0-9]{2}:{1}[0-9]{2}:{1}[0-9]{2}", self.Line)).group()

    def findMessage(self):

        self.Message = (re.search(f"{self.AppType}.*: (.*)", self.Line), re.I)

    def findIPAdresses(self):

        IPAdresses = re.findall("[0-9]{1,3}\.{1}[0-9]{1,3}\.{1}[0-9]{1,3}\.{1}[0-9]{1,3}", self.Line)

        return IPAdresses