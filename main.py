from os import listdir as L
from re import findall as F
f=L('/input')[0]
open('/output/'+f[:-3]+'.out','w').write(str(sum(map(int,F(rb'took=(\d{1,30})ms',open('/input/'+f,'rb').read())))))
