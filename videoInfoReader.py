#!/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import json

def get_dir(path: str) -> list:
    if not os.path.exists(path):
        exit(-1)
    if os.path.isfile(path):
        exit(-2)
    
    allDir = os.listdir(path)
    if not allDir:
        exit(-3)
        
    os.chdir(path)
        
    return allDir
    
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
        allVideoInfo[i] = jsonVideoInfo["title"]
            
        os.chdir("..")
        
    return allVideoInfo

def argument() -> str:
    arg = sys.argv
    arg = arg[1:]
    
    if not arg or arg == [] or arg == ['']:
        return ""
    
    return arg[0]

def main():
    arg = argument()
    if not arg:
        path: str = input("请输入缓存路径：")
    else:
        path: str = arg
    allDir: list = get_dir(path)
    # print(allDir, len(allDir))
    allVideoInfo: dict = read_info(allDir)
    
    return allVideoInfo

if __name__ == "__main__":
    allVideoInfo = main()
    
    for i, j in allVideoInfo.items():
            print(i + "\t" + j)
    