from shutil import copytree, ignore_patterns, copy2
from datetime import datetime
from filesize import Size
from pathlib import Path
from delete import Delete


class Bak:
    def __init__(self, path):   
        self.path = path                                       # 'path.txt'
        self.src, self.dst, self.pattern, self.delet = self.__file_read()
        self.src = self.src.strip('\n').strip()
        self.dst = self.dst.strip()
        #print(self.delet)
        #print(self.dst)
        self.d = Delete(self.dst, int(self.delet))            # создание объекта - удаление папок
        self.dst = self.__new_folder()                        # окончательный путь назначения 
        self.pattern = self.pattern.strip().split(',')        # pattern (исключаемые каталоги и файлы при копировании)
        self.s = Size(self.dst)                               # размер скопированной папки


    def __file_read(self):
        if Path(self.path).exists():
            with open(self.path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
                if len(lines)<4:
                    print("в файле path.txt проверьте наличие путей источника и назначения!, паттерна исключения каталогов(файлов), временной период для удаления папок")
                    input('Нажмите Enter для выхода...')
                    exit(1)
                return lines
        else:
            print("Отсутствует файл: path.txt")
            input('Нажмите Enter для выхода...')
            exit(1)

    def time_copy(self):
        return datetime.now()

    def __new_folder(self):
        return f'{self.dst+"\\"+self.time_copy().strftime("%d-%m-%Y")}'  # путь назначения

    def create_folder(self):
        #print(self.dst)
        try:
            if not Path(self.dst).exists():
                Path(self.dst).mkdir(parents=True, exist_ok=True) 
        except FileNotFoundError:
            print(f"Системе не удается создать папку назначения по указаннному пути: {self.dst}")
            print("Копирование отменено!")
            input('Нажмите Enter для выхода...')
            exit(1)

    def list_sub_folders(self, src_path):
        # генератор для перебора подпапок
        sub_dirs = (str(path) for path in Path(src_path).iterdir())  #if not path.is_file()
        return sub_dirs

    def copy_sub_folder(self):
        #print(self.list_sub_folders(self.src))
        it = self.list_sub_folders(self.src)
        for src in it:
            if not Path(src).is_file():
                print(f"копируется папка: {src}")
                copytree(src, self.dst+"\\"+src[len(self.src)+1:], ignore=ignore_patterns(*self.pattern), dirs_exist_ok=True)
            else:
                print(f"копируется файл: {src}")
                copy2(src, self.dst+"\\"+src[len(self.src)+1:])
                #copytree(src, self.dst+"\\"+src[len(self.src)+1:], ignore=ignore_patterns(*self.pattern), dirs_exist_ok=True)   



    def backup(self):
        # path = self.__file_read()
        # src = path[0][0:-1].strip()    
        # dst = path[1].strip()
        #print(self.src)
        #print(self.dst)
        #print(self.pattern)
        print("Копирование началось ...")
        self.copy_sub_folder()
        #copytree(self.src, self.dst, ignore=ignore_patterns(*self.pattern), dirs_exist_ok=True)
        print("Копирование успешно завершено!")
        

            



