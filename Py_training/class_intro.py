class abc:
    def __init__(self,name,age):
        self.name = name 
        self.age = age

    def sing(self,song):
        return "{} sings {}".format(self.name,song)
    def dance(self,dance):
        return "{} is dancing {}".format(self.name,dance)
    def agee(self):
        return "{} is of {} yrs old".format(self.name,self.age)
    
blu= abc("Blu", 10)
print(blu.sing("Happy"))
print(blu.dance("Hip-Hop"))
print(blu.agee())     #  int is not function name and parameteer(ambicuous/ confuse)