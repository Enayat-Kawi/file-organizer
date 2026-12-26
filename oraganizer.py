import os 
import shutil
files = os.listdir('test')
for file in files:
    source = os.path.join('test', file)
    if not os.path.isfile(source):
        continue    
    ending = os.path.splitext(file)[1]
    ending =ending[1:]
    if ending == '':
        ending = 'other'
    print(f"{file} -> {ending}")
    folder = os.path.join('test', ending)
    os.makedirs(folder, exist_ok=True)
    shutil.move(source, folder)
 