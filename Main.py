from input import UserInput
from output import Output
from LogFile import LogFile
from LogFile import LogEntry
from methode import SSHD_Log_Entry


filePath = UserInput().input_filepath()

if filePath is not None:
    with open(filePath, "r", encoding = "utf-8") as file:
        maxTrys = UserInput().input_rule()

        log = LogFile(file)
        log.findTotalLines()
        log.extractFileInfo()

        SSHD = SSHD_Log_Entry()
        SSHD.process(log, maxTrys)

        output = Output(SSHD, filePath, log.LineTotal, maxTrys)
        output.output_terminal()
        output.output_file()
