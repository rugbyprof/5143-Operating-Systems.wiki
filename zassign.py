import os
import subprocess
import re
import random
import pprint

def clean(your_string):
    return re.sub(r'\W+', '', your_string)

fp = open("_Sidebar.md","r")

users = ['Augustine',
'Diekhoff',
'Fasanya',
'Glebe',
'Gurbuz',
'Kilari',
'Matamoros',
'Moturu',
'Stanley',
'Sun',
'Walker']

udict = {}


lines = fp.readlines()

pages = []

for line in lines:
    if "--" in line:
        continue
    line = clean(line)
    if len(line.strip()) > 0:
        pages.append(line)

random.shuffle(pages)
print(len(pages))

for user in users:
    udict[user] = []

while len(pages) > 0:
    for user in users:
        udict[user].append(pages.pop(0))


pprint.pprint(udict)