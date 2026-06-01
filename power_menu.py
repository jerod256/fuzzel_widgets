#!/usr/bin/env python3 

'''
--written by Liz Boudreau @2026
--I used google gemini as a reference but this was all hand-written code
--this script is licensed under the GPL 2.0
--This script will call fuzzel and display power menu options and then execute those options
--required to run the scripts (dependencies): python3, fuzzel, linux, systemd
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

task_options: list[tuple[str,list[str]]] = [
    ("Shutdown", ["systemctl", "poweroff"]),
    ("Reboot", ["systemctl", "reboot"]),
    ("Suspend", ["systemctl", "suspend"]),
    ("Logout", compositor_running(compositor_list))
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


#Main Execution

executionaction(runmenu(menu_stringgen(task_options)), task_options, True)
