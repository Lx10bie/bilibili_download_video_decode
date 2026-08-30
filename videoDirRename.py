#!/bin/env python3
# -*- coding: utf-8 -*-

import os
import videoInfoReader

# 清洗文件名
def fix_name(name: str) -> str:
    invalid = r'\/:*?"<>|'
    for char in invalid:
        name = name.replace(char, '-')
    return name

def write_dir_info(allVideoInfo: dict) -> None:
    with open("Lx_bilibili_video_info", "w", encoding="utf-8") as f:
        for i, j in allVideoInfo.items():
            # info = f"{i}/Lx~,!Delimiter!,~Lx/{fix_name(j)}\n"
            info = f"{i}\t{fix_name(j)}\n"
            f.write(info)
            
def id_to_name(allVideoInfo: dict) -> None:
    for i, j in allVideoInfo.items():
        j = fix_name(j)
        
        loop = 0
        while os.path.exists(j):
            j = j + "_" + str(loop)
            loop += 1
        
        os.rename(i, j)
        
    with open("Lx_to_title", "w", encoding="utf-8") as f:
        f.write("")
            
def name_to_id() -> None:
    allText = ""
    with open("Lx_bilibili_video_info", "r", encoding="utf-8") as f:
        allText = f.read()
        
    allText.strip()
    
    print()
    print(allText)
    
    dirDict = dict()
    for i in allText.split("\n"):
        if not i:
            break
        
        # row = i.split("/Lx~,!Delimiter!,~Lx/")
        row = i.split("\t")
        id = row[0]
        name = row[1]        
        dirDict[id] = name
        
        if not os.path.exists(name):
            print("校验失败！")
            print("ERROR:", name, "不存在！")
            exit(-1)

    for i, j in dirDict.items():
        print(j, "->", i)
        os.rename(j, i)
        
    os.remove("Lx_to_title")
        
def main() -> None:
    allVideoInfo = videoInfoReader.main()
    
    choInp = ""
    pdChoInp: bool = False
    if os.path.exists("Lx_to_title"):
        pdChoInp = True
        choInp = "1: 进行标题转id   2:退出："
    else:
        # 只能在没转id前进行写入文件夹信息
        write_dir_info(allVideoInfo)
        choInp = "1: 进行id转标题   2:退出："
    
    while True:
        try:
            cho = int(input(choInp))
            if 1 > cho > 2:
                continue
                
        except Exception:
            continue
        else:
            break
    
    if pdChoInp:
        if cho == 1:
            name_to_id()
        else:
            exit(0)
    else:
        if cho == 1:
            id_to_name(allVideoInfo)
        else:
            exit(0)
            
if __name__ == "__main__":
    main()
    