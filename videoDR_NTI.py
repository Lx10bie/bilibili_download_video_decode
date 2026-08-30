#!/bin/env python3
# -*- coding: utf-8 -*-

import os
import json
import videoDirRename
import videoInfoReader

def read_info(allDir: list) -> dict:
    allVideoInfo = dict()
    for i in allDir:
        if os.path.isfile(i):
            continue
        
        os.chdir(i)
        
        if not os.path.isfile("videoInfo.json"):
            os.chdir("..")
            continue
        
        videoIndo = str()
        with open("videoInfo.json", "r", encoding="utf-8") as f:
            videoIndo = f.read()
        
        jsonVideoInfo = dict()
        try:
            jsonVideoInfo = json.loads(videoIndo)
        except Exception as e:
            print("read_info: json.loads(videoIndo)", e)
            
        # print(jsonVideoInfo["title"])
        allVideoInfo[jsonVideoInfo["cid"]] = i
            
        os.chdir("..")
        
    return allVideoInfo

def main():
    print("进行修复")
    arg = videoInfoReader.argument()
    if not arg:
        path: str = input("请输入缓存路径：")
    else:
        path: str = arg
    allDir: list = videoInfoReader.get_dir(path)
    # print(allDir, len(allDir))
    allVideoInfo: dict = read_info(allDir)
    
    return allVideoInfo

if __name__ == "__main__":
    allVideoInfo = main()
    videoDirRename.write_dir_info(allVideoInfo)
    
    videoDirRename.main()
