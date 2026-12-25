from draw import *
f=Font('../../fonts/earlier/ShanZiJianZiPu.otf')
R=[[r'\6g',r'\5t',r'\6m',r'\4i',r'\5b',r'\3u',r'\1d',r'\2z',r'\4gi',r'\5mt',r'\6mg'],
[r'\3g/s',r'\6t/da^9',r'\6m/da^7',r'\4i/da^7/6',r'\3g/zh^9',r'\4g/mi^9',r'\6t/da^6/4',r'\7m/da^6/2/zhu',r'\5g/mi^7/9/ch',r'\7t/sh^7',r'\5t/mi^10/8'],
[r'\7/da^7/6||\6/s',r'\7/mi^9||\5/s',r'\2/mi^10||\5/s',r'\4/da^9||\7/s',r'\6g/da^9||\1',r'\6||\1',r'\7/mi^9|f\5/s',r'\2/zh^12||\3/s','||',r'\|f',r'\tc3s'],
[r'\li-z6-5',r'\li-z5-4/sh^7',r'\sr1-z3',r'\6g/da^9-s-z7-6',r'\6g/da^9-x-z7',r'\yin',r'\nao',r'\zhu',r'\jin',r'\fu',r'\qia'],
[r'\6',r'\5',r'\1',r'\6/s',r'\6g/jiu',r'\6g/da^13/b',r'\6g/da/wai',r'\6g/da^13/fa',r'\dou',r'\fan',r'\fanz']]
sheet(f,R,'cur.png',cell=(170,200),size=95)
for t in (r'\6g',r'\6t/da^9',r'\7/da^7/6||\6/s'): print(t,f.shape(t))
