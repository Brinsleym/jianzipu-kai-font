from draw import *
ROWS=[[r'\6g',r'\7t/da^7/6',r'\4g/mi^10/8',r'\5i/s',r'\6t/da^7/6/zhu',r'\3g/da^9/ch',r'\7',r'\5/zh^9',r'\2z/sh^7',r'\4mt/da^6/4',r'\5t/fa',r'\5t/da^9/fa'],
[r'\7/da^7/6||\6/s',r'\7||\2',r'||',r'|f',r'\1||',r'\6g/da^9||\1g/s',r'\7/da^7/zhu||\6/mi^10/8',r'\5/s|f\3',r'\tc3s'],
[r'\7t/da^7/6-s-z7-6',r'\6g-x-z10-8',r'\li-z6-5/sh^7',r'\li-z7-6/s',r'\sr1-z4',r'\yin',r'\nao',r'\dai',r'\qia',r'\fu',r'\jin',r'\4/jiu'],
[r'\1g/mi/wai',r'\3m/da^13/b',r'\5b/da^11',r'\7u/da^8',r'\2d/s',r'\5mg/da^7',r'\6gi/da^7/9',r'\7-x',r'\4g/ch',r'\3t/zhu',r'/da',r'^7']]
if __name__=='__main__':
    sheet(Font('JianzipuKai.ttf'),ROWS,'new.png',size=135,cell=(180,215),base=.66)
    f=Font('JianzipuKai.ttf')
    for t in (r'\7/da^7/zhu||\6/s',r'\5t/fa',r'\5t/da^9/fa',r'\6t/da^7/6/zhu',r'\7-s||\6'): print(t,f.shape(t))
