from input import UserInput
from output import Output
from LogFile import LogFile
from LogFile import LogEntry
from methode import SSHD_Log_Entry


filePath = UserInput().input_filepath

if filePath:
    maxTrys = UserInput().input_rule

    log = LogFile(filePath)
    log.findTotalLines()
    log.extractFileInfo()

    SSHD = SSHD_Log_Entry()
    SSHD.process(log, maxTrys)

    Output(SSHD, filePath, log.LineTotal)


