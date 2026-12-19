class IOString:
    def __init__(self, str):
        self.str=str
    def getstring(self):
        self.str=input('Enter a string')
    def printstring(self):
        print('The string is', self.str.upper())

strr=IOString('fortnite')
strr.getstring()
strr.printstring()

