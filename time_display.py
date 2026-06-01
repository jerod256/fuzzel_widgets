#!/usr/bin/env python3 

'''
--written by Liz Boudreau @2026
--I used google gemini as a reference but this was all hand-written code
--this script is licensed under the GPL 2.0
--This script will call fuzzel and display the time and date
--selecting anything will simply exit
--required to run the scripts (dependencies): python3, fuzzel, linux, systemd
'''

import subprocess
import datetime

def get_time() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

task_options: list[tuple[str,list[str]]] = [
    (get_time(), [""])
] #end task_options

def menu_stringgen(
        taskoptions: list[tuple[str,list[str]]]
) -> str:
    returnstr: str = ""
    for i in taskoptions:
        returnstr += i[0] + "\n"
    #end for
    return returnstr.rstrip()
#end menu_stringgen

def runmenu(
        optstring: str
) -> str:
    returnchoice: subprocess.CompletedProcess[str] = subprocess.run(
        ["fuzzel","--dmenu"],
        input=optstring,
        capture_output=True,
        text=True
    ) #end returnchoice <- subprocess execution
    return returnchoice.stdout.strip()
#end runmenu

#Main Execution
_ = runmenu(menu_stringgen(task_options))
