#!/usr/bin/env python3 

'''
--written by Liz Boudreau @2026
--I used google gemini as a reference but this was all hand-written code
--this script is licensed under the GPL 2.0
--This script will call fuzzel and display battery charge, power mode and power profile
--augmentation of the menu will be to allow selecting of power profile to then change it
--required to run the scripts (dependencies): python3, fuzzel, linux, systemd, running power-profiles-daemon
'''

import subprocess
import sys

compositor_list: list[tuple[str, list[str]]] = [
    ("hyprland", ["hyprctl", "eval", "hl.dispatch(hl.dsp.exit())"]),
    ("sway", [""]),
    ("mangowc", [""]),
    ("river", ["",""])
] #end compositor_list

def compositor_running(
        compositorlist: list[tuple[str, list[str]]]
) -> list[str]:
    for i in compositorlist:
        complog: subprocess.CompletedProcess[str] = subprocess.run(
            ["pgrep",i[0]],
            capture_output=True,
            text=True
        ) #end complog <- subprocess execution
        if complog.stdout:
            return i[1]
        #end if
    #end for
    return ["ERROR"]
#end compositor_running

# returns battery statistic from linux filesystem
def getbatstats(
    statname: str
)-> str:
    read_data: str = ''
    if statname == 'charge':
        with open(file='/sys/class/power_supply/BAT0/capacity', mode='r', encoding="utf-8") as file:
            read_data = file.read()
        return read_data.rstrip()
    elif statname == 'status':
        with open(file='/sys/class/power_supply/BAT0/status', mode='r', encoding="utf-8") as file:
            read_data = file.read()
        return read_data.rstrip()
    elif statname == 'power-profile':
        complog: subprocess.CompletedProcess[str] = subprocess.run(
            ["powerprofilesctl", "get"],
            capture_output=True,
            text=True
        ) #end complog <- subprocess execution
        return complog.stdout.rstrip()
    else:
        return '0'
#end getbatstats

task_options: list[tuple[str,list[str]]] = [
    ("Battery Charge    : "+getbatstats('charge'), [""]),
    ("Power Mode        : "+getbatstats('status'), [""]),
    ("Power Profile     : "+getbatstats('power-profile'), [""])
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

def executionaction(
        chosenaction: str,
        actiontable: list[tuple[str,list[str]]],
        doexit: bool = False
):
    for i in actiontable:
        if chosenaction == i[0]:
            _ = subprocess.run(i[1], capture_output=False)
            if doexit:
                sys.exit(0)
            #end if
        #end if
    #end for
    if doexit:
        _ = subprocess.run(["notify-send","exited without action "], capture_output=False)
        sys.exit(1)
    #end if
#end executionaction

re_var: str = runmenu(menu_stringgen(task_options))
print(re_var)
for i in task_options:
    if i[0] == re_var:
        print(i[0], "match found")
#Main Execution
