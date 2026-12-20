#This file extracts all information from the Log File for the Log Analyzer Project
#Author: Alexander Gerken
#Version: 0.1.2 (20.12.26 13:00)

"""
#only for testing purposes! Delete for final version
def main():
    
    log = LogFile(file)

    log.SSHD(1).Timestamp
"""

import re

#LogFile find and saves the total amount of Lines in the file. Also saves the File_Object and saves the sorted LogEntry Objects in AppType Dictionarys
class LogFile:

    def __init__(self, file):
        self.File = file
        self.LineTotal = 0
        self.SSHD = {}          # "1" : logentry Object 
        self.Nginx = {}
        self.Kernel = {}
        self.App = {}

    #Creates LogEntry object, reads a line and sends both to AppType method
    def extractFileInfo(self):
        
        for currentLine in range(1, self.LineTotal):
            
            entry = LogEntry(self.File.readline())
            entry.findAppType(currentLine, self)

        self.File.seek(0)
    
    #finds the total amount of Lines in the file        
    def findTotalLines(self):

        #creates a sequence of 1s as long as the amount of lines in the file and adds them together  
        #self.LineTotal = sum(1 for _ in self.File)
        for lines in self.File:
            self.LineTotal += 1
        self.File.seek(0)


#LogEntry finds and saves all relevant info from one line like App Type, Timestamp or IP-Adresses
class LogEntry():

    #all varibles are type string except IsFailure
    def __init__(self, line):
        self.Line = line        #Sep 1 09:10:00 auth1 sshd[1234]: Failed password for invalid user admin from 203.0.113.50 port 50000 ssh2
        self.AppType = ""       #sshd
        self.Time = ""          #Sep 1 09:10:00
        self.IP = ""            #203.0.113.50
        self.Target = ""        #invalid user admin
        self.Message = ""       #Failed password for invalid user admin from 203.0.113.50 port 50000 ssh2
        self.IsFailure = ""     #True
    
    #Determines the App Type and calls the fitting method of either LogFile or LogEntry
    def findAppType(self, currentLine, file):
        
        #searches for sshd, nginx, kernel or app and ignores case sensitivity
        #writes only lowercase string in app
        appType = re.search("(sshd|nginx)|(kernel|app)", self.Line, re.I)

        #checks if regex found an appType and returns if not
        if not appType:
            return
        else:
            self.AppType = (appType.group()).lower()

        #untested! verification needed
        match self.AppType:
            case "sshd":
                self.SSHD() 
                file.SSHD[str(currentLine)] = self
                
            case "nginx":
                self.Nginx()
                file.Nginx[str(currentLine)] = self

            case "kernel":
                self.Kernel()
                file.Kernel[str(currentLine)] = self

            case "app":
                self.App()
                file.App[str(currentLine)] = self
    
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

        self.Target = (re.search("for (.*?) from", self.Line, re.I)).group()
        
        self.isObjectValid()

    def Nginx(self):

        self.findTimestamp()
        #missing code

    def Kernel(self):

        self.findTimestamp()
        #missing code

    def App(self):

        self.findTimestamp()
        #missing code
    
    #finds the Timestamp and saves it in Time
    def findTimestamp(self):

        self.Time = (re.search(r"[a-zA-Z]{3}\s+[0-9]{1,2}\s+[0-9]{2}:{1}[0-9]{2}:{1}[0-9]{2}", self.Line)).group()

    #finds the Message (everything after "AppType: ") and saves it in Message
    def findMessage(self):

        self.Message = (re.search(f"{self.AppType}.*: (.*)", self.Line, re.I)).group(1)

    #finds all IP-Adresses and returns them in a list
    def findIPAdresses(self):

        IPAdresses = re.findall(r"[0-9]{1,3}\.{1}[0-9]{1,3}\.{1}[0-9]{1,3}\.{1}[0-9]{1,3}", self.Line)

        return IPAdresses

    #checks if every entry is filled
    def isObjectValid(self):

        if not self.Time:
            self.Time = "Missing"

        if not self.Message:
            self.Message = "Missing"

        if not self.IP:
            self.IP = "Missing"

        if not self.Target:
            self.Target = "Missing"
        """
        if not self.IsFailure:
            self.IsFailure = "Missing"
        """