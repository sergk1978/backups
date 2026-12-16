# from pathlib import Path
# from collections import Counter
# from shutil import rmtree
# import time

# Объединение компонентов пути
# print(Path('usr') / 'bin' / 'spam')
# print(Path.home())
# print(Path.cwd())
# print(Path('filesize.py').is_file())
# print(Path('backup.py').stat().st_size)
# print(Path('backup.py').stat())

# print(Path(Path.cwd()) / 'test3')
# for f in Path(Path.cwd()).iterdir():
#     print(f)

# dirs = [str(f) for f in Path(Path.cwd()).iterdir()]
# print(dirs)

# print(Path(__file__).parent)
# print(Path('backup.py').suffix)
# print(list(map(lambda x: str(x)[18:], Path.cwd().glob("*.py"))))
# print(Counter(path.suffix for path in Path.cwd().iterdir()))

# print(Path.cwd())

# try:
#     rmtree(Path(Path.cwd() / 'test3'))
# except FileNotFoundError: 
#     print('нет такого каталога')    

# print(Path('backup.py').stat().st_ctime)
# print(Path('backup.py').stat().st_mtime)

# dir_timestamp = Path('build').stat().st_mtime
# print(dir_timestamp)
# dir_delta = (time.time() - dir_timestamp) #// (60 * 60 * 24) 
# print(dir_delta)
# print(dir_delta // (60 * 60 * 24) )
# rmtree(Path('test4'))

# def dir_list_2():
#     # добавление папок по дате, если созданы больше x дней(для теста)
#     dirs = (str(path) for path in Path("D:\\DISTRIB").iterdir()) #D:\\Python\\backups\\test3
#     return dirs

# it = dir_list_2()
# print(it.__sizeof__())
# # for i in it:
#     print(i)

# def dir_list_3():
#     # добавление папок по дате, если созданы больше x дней(для теста)
#     dirs = [str(path) for path in Path("D:\\DISTRIB").iterdir()] #D:\\Python\\backups\\test3
#     return dirs  

# it2 = dir_list_3()
# print(it2.__sizeof__())

# for dir in self.dir_list():
#                 #############
#                 # замена прав у папок и файлов на полные во избежание ошибки PermissionError: [WinError 5] Отказано в доступе
#     dir = Path(dir)
#     for item in dir.rglob('*'):

#                 ##############
#         copytree(self.src, self.dst, ignore=ignore_patterns(*self.pattern), dirs_exist_ok=True)
#         print(f'Скопирована папка - {dir}')

# n = 11
# a = [int(i) for i in '4 2 4 7 5 4 5 3 8 3 10 5'.split(' ')]  #10 4 7 5 4 5 3 8 3 2 5'
# print(a)
# vasia = [a[i] for i in range(0, n+1) if i%2==0]
# masha =  [a[i] for i in range(0, n+1) if i%2!=0]

# print(vasia)
# print(masha)

# print(min(vasia))
# print(max(masha))


# print(sum(vasia))
# print(sum(masha))
# print(sum(vasia)-sum(masha))