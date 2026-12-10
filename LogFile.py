#only for testing purposes! Delete for final version
def main():
    
    file = LogFile()

import re

class LogFile:

    #review whats necessary in ()
    def __init__(self, lTotal, file, sshd, nginx, kernel, app):
        self.LineTotal = lTotal
        self.File = file
        self.SSHD = sshd
        self.Nginx = nginx
        self.Kernel = kernel
        self.App = app

    def extractFileInfo():
        

        
        return 


class LogEntry():
    
    #all varibles are type string
    #review whats necessary in ()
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

        #review what needs to be in ()
        entry = LogEntry()

        #readline does not work like that
        entry.line = file.readline(lineNr)
        
        entry.findAppType(lineNr, file)
    
    #Determines the App Type and calls the fitting method of either LogFile or LogEntry
    def findAppType(self, lineNr, file):
        
        #searches for sshd, ngnix, kernel or app and ignores case sensitivity
        #writes only lowercase string in app
        appType = re.search("(sshd|nginx)|(kernel|app)", self.Line, re.I)

        #checks if line is valid
        if not appType:
            return
        else:
            self.AppType = (appType.group()).lower()

        #untested! verification needed
        match self.AppType:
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

        if FailOrPass.lower() == "failed":
            self.IsFailure = True

        elif FailOrPass.lower() == "accepted":
            self.IsFailure = False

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

    def isObjectValid(self):

        if not self.Time:
            self.Time = "Missing"

        if not self.Message:
            self.Message = "Missing"

        if not self.IP:
            self.IP = "Missing"

        if not self.Target:
            self.Target = "Missing"

        if not self.IsFailure:
            self.IsFailure = "Missing"