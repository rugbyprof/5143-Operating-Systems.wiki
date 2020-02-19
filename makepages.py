import os
import subprocess

fp = open("/Users/griffin/1-Courses/5143-Operating-Systems.wiki/_Sidebar.md","r")

lines = fp.readlines()

pages = []

for line in lines:
    if "--" in line:
        continue
    line = line.strip()
    line = line.replace('#','')
    line = line[4:-2]
    title = line.strip()
    line = line.replace(' ','-')
    line = line.replace('/','')
    line = line.replace('&','and')
    fname = line + '.md'
    f = os.path.join("/Users/griffin/1-Courses/5143-Operating-Systems.wiki/",fname)
    print(fname)
    ff = open(f,"w")
    ff.write("## "+title+"\n#### Updated: 13 Feb 2020 @ 2320\n<sup>Updated By: Whoever Authored Page</sup>\n\n")
    #subprocess.call(['echo', "## "+title , ">", f])
    ff.close()

    