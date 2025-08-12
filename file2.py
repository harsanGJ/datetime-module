import random , time
def user(startdate,enddate):
    print("printing random date between ", startdate,"and",enddate)
    num=random.random()
    dateformat="%m/%d/%Y"
    st=time.mktime(time.strptime(startdate,dateformat))
    et=time.mktime(time.strptime(enddate,dateformat))
    rt=st+num*(et-st)
    randomdate=time.strftime(dateformat,time.localtime(rt))
    return randomdate

print("randomdate=",user("1/1/2016","12/12/2025"))