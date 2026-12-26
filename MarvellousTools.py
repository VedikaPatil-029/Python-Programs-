def filterX(Task,Elements):
    Result =[]
    for no in Elements:
        Ret = Task(no)
        if (Ret==True):
            Result.append(no)
    return Result


def mapX(Task,Elements):
    result =[]
    for no in Elements:
        Ret = Task(no)
        result.append(Ret)
    return result


 #[3,7,9]
def ReduceX(Task,Elements):
    Ret = 0  # creation of variable
    for no in Elements:
        Ret = Task(Ret ,no)
    return Ret
