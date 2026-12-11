import os
f=os.listdir('/input')[0]
b=open('/input/'+f,'rb').read()
open('/output/'+f[:-2]+'out','wb').write(b'\n'.join(sorted(b[:-1].split(b'\n')))+b'\n')
