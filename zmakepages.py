import os
import subprocess

OverWrite = False

fp = open("_Sidebar.md","r")

lines = fp.readlines()

pages = []

for line in lines:
    if "--" in line:
        continue
    line = line.strip()
    line = line.replace('#','')
    line = line[4:-2]
    title = line.strip()
    line = line.replace('[','')
    line = line.replace(' ','-')
    line = line.replace('/','')
    line = line.replace('&','and')
    if len(line.strip()) > 0:
        fname = line + '.md'
        f = os.path.join("/Users/griffin/Code/Courses/1-Current_Courses/5143-Operating-Systems.wiki/",fname)
        print(fname)

    if OverWrite:
        ff = open(f,"w")
        ff.write("## "+title+"\n#### Updated: 13 Feb 2020 @ 2320\n<sup>Updated By: Whoever Authored Page</sup>\n\n")
    else:
        print(f"OverWrite is: {OverWrite}")
    subprocess.call(['echo', "## "+title , ">", f])
    ff.close()

    