def gsal(bsal):
    return bsal+allowance(bsal)
def nsal(bsal) :
    return gsal(bsal) - deduction(bsal)
def allowance(bsal):
    hra = bsal*0.3
    ta = bsal*0.2
    da = bsal*0.1
    return hra + ta + da

def deduction(bsal):
    pf = bsal*0.12
    if bsal>10000:
        ptax =200
    else:
        ptax = 0
    ins =350

    return pf+ptax+ins

bsal = int(input("Enter the basic salary:"))
print("salary slip")
print("basic salary slip:",bsal)
print("allowance", deduction(bsal))
print("basic annual salary slip:",12*bsal)
