import re,glob
p,=glob.glob('/input/*')
open('/output'+p[6:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))))
