import os
import os.path #文件夹遍历函数
#获取目标文件夹的路径
filedir = 'C:/Users/Lenovo/Downloads/CPU_signle_2/CPU_signle/data_path.srcs/sources_1/new'
#获取当前文件夹中的文件名称列表
filenames=os.listdir(filedir)
#打开当前目录下的result.txt文件，如果没有则创建
f=open('C:/Users/Lenovo/Desktop/resultsingal.txt','w')
#先遍历文件名
for filename in filenames:
    filepath = filedir+'/'+filename
    #遍历单个文件，读取行数
    for line in open(filepath):
        f.write('文件名：'+filename)
        f.writelines(line)
    f.write('/n')
#关闭文件
f.close()