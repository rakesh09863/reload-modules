import reload1 as r,time,importlib
def dispshare(d):
    print('-'*50)
    print('\tshare name\tshare value')
    print('-'*50)
    for k,v in d.items():
        print('\t\t{}\t\t{}'.format(k,v))
d=r.shareinfo()
dispshare(d)
print('i am going to sleep after 10 seconds')
time.sleep(10)
print('out off sleep')
importlib.reload(r)
d=r.shareinfo()
dispshare(d)

