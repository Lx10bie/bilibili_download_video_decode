#!/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
# import json
# import moviepy
# import mimetypes

soundPath: str = str()
videoPath: str = str()
currentDir = os.path.abspath(__file__).rsplit("/", 1)[0]

# def get_mime_type(filePath) -> str:
#     # 获取文件的MIME类型
#     return str(mimetypes.guess_type(filePath)[0])

# def PD_file_mime(filePath: str, mimetype: str):
#     file_mime_type = get_mime_type(filePath)
#     print(filePath, file_mime_type)
#     return mimetype in file_mime_type

# 清洗文件名
def fix_name(name: str):
    invalid = r'\/:*?"<>|'
    for char in invalid:
        name = name.replace(char, '-')
    return name

def scan_bilibili_dir(bilibiliDir: str) -> list:
    while True:
        if not bilibiliDir:
            print("bilibili视频缓存目录为空")
            bilibiliDir = input("请重新输入：")
            continue
        if not os.path.exists(bilibiliDir):
            print("bilibili视频缓存目录不存在")
            bilibiliDir = input("请重新输入：")
            continue
        if not os.path.isdir(bilibiliDir):
            print("指定的bilibili视频缓存目录不是文件夹")
            bilibiliDir = input("请重新输入：")
            continue
        break
    
    dirs: list = os.listdir(bilibiliDir)
    
    tmp: list = list()
    for dir in dirs:
        if not os.path.isdir(bilibiliDir + "/" + dir):
            continue
        
        num = 0
        subDir = os.listdir(bilibiliDir + "/" + dir)
        for i in subDir:
            if i.endswith("m4s"):
                num += 1
                
        if num != 2:
            continue
        
        tmp.append(bilibiliDir + "/" + dir)
        
    if len(tmp) == 0:
        bilibiliDir = ""
        print("指定的并不是bilibili视频缓存目录，或者您没有缓存视频")
        bilibiliDir = input("请重新输入：")
        tmp = scan_bilibili_dir(bilibiliDir)
        return tmp
        
    return tmp
        

def scan_resource(resourcePath: str):
    global videoPath
    global soundPath
    
    resources = os.listdir(resourcePath)
    
    tmp = dict()
    for resource in resources:
        if resource.endswith("m4s"):
            size = round(os.stat(resourcePath + "/" + resource).st_size / 1024 / 1024, 2)
            tmp[resourcePath + "/" + resource] = size
            print(resource, size, "MB")

    if len(tmp) != 2:
        exit(-1)
    
    values = list(tmp.values())
    keys = list(tmp.keys())
    if values[0] > values[1]:
        videoPath = keys[0]
        soundPath = keys[1]
    else:
        videoPath = keys[1]
        soundPath = keys[0]
    
    return videoPath, soundPath

def read_videoInfo(subDir: str):
    with open(subDir + "/" + "videoInfo.json") as f:
        info = f.read()
        
    title = re.search('{.*?,"title":"(.*?)",.*?}', info)
    if not title:
        return None
    title = title.group(1)
    
    title = fix_name(title)
    return title

def decode_resource(videoPath: str, soundPath: str, title: str, decodeDir: str = currentDir):
    while True:
        if not decodeDir:
            print(f"未指定，自动设置为脚本位置：{decodeDir}")
            decodeDir = currentDir
        if not os.path.exists(decodeDir):
            print(f"指定的文件夹不存在：{decodeDir}")
            decodeDir = input("请重新输入：")
            continue
        if not os.path.isdir(decodeDir):
            print(f"指定的不是文件夹：{decodeDir}")
            decodeDir = input("请重新输入：")
            continue

        try:
            tmpDir = f"{decodeDir}/tmp"
            if not os.path.exists(tmpDir):
                os.mkdir(tmpDir)
                
            tmpDir = f"{decodeDir}/tmp/{title}"
            if not os.path.exists(tmpDir):
                os.mkdir(tmpDir)
                
            if os.path.exists(tmpDir):
                if os.path.isdir(tmpDir):
                    break
        except PermissionError as e:
            print(f"无权访问制定的文件夹：{decodeDir}")
            decodeDir = input("请重新输入：")
    
    tmpDir = f"{decodeDir}/tmp/{title}"
    
    with open(videoPath, "rb") as f:
        video = f.read()[9:]
    with open(f"{tmpDir}/decode.mp4", "wb") as f:
        f.write(video)
    video = None
    
    with open(soundPath, "rb") as f:
        sound = f.read()[9:]
    with open(f"{tmpDir}/decode.mp3", "wb") as f:
        f.write(sound)
    sound = None

if __name__ == "__main__":
    bilibiliDir = input("请指定bilibili视频缓存文件夹：")
    decodeDir = input("请指定解析后文件存放文件夹：")
    
    bilibiliDir = bilibiliDir[:len(bilibiliDir) - 1] if bilibiliDir.endswith("/") else bilibiliDir
    decodeDir = decodeDir[:len(decodeDir) - 1] if decodeDir.endswith("/") else decodeDir
    
    dirs = scan_bilibili_dir(bilibiliDir)
    for dir in dirs:
        title = read_videoInfo(dir)
        if not title:
            title = input("无法识别json中的标题，请自行输入：")
        videoPath, soundPath = scan_resource(dir)
        print(videoPath, soundPath)
        decode_resource(videoPath, soundPath, title, decodeDir)
