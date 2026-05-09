# -*- coding: utf-8 -*-
"""
Created on Sat Jun 21 15:30:18 2025

@author: atavo
"""
import csv,os,time
from datetime import date
def date_to_num(day):
    try:
        return date.fromisoformat(day)
    except:
        return date.fromisoformat("2038-01-01")
def num_to_date(num):
    return num.isoformat()
last_modified=time.strftime('Last updated %Y-%m-%d @ %H:%M:%S UTC',time.gmtime(os.stat('hard_levels.tsv').st_mtime))
ov_groups={}
with open('hard_levels.tsv') as file:
    levels=list(csv.DictReader(file,delimiter='\t'))
    lset=set()
    for i in levels:
        assert i['Name'] not in lset, 'DUPLICATE LEVEL NAME'
        lset.add(i['Name'])
    assert 'Automatic Level' in lset,'GAP DETECTED'
def dupelist():
    lists=[]
    i=date_to_num('2038-01-19')
    while True:
        temp=[j for j in levels if date_to_num(j['Date'])<i and '^' not in j['OV']][:50]
        if len(temp)==0:
            break
        i=max([date_to_num(j['Date']) for j in temp])
        temp=[[0,num_to_date(i)]]+temp
        lists.append(temp)
    with open('output2.txt','w') as output:
        for k in range(51):
            if k>0:
                output.write(f'{k}\t')
                for snapshot in lists:
                    try:
                        entry=snapshot[k]
                        entry['Name']=entry['Name']
                        if entry['Showcase Link'] not in ['','-']:
                            output.write(f'=HYPERLINK("{entry["Showcase Link"]}","{entry["Name"]}")\t')
                        elif entry['Verification Link']!='':
                            output.write(f'=HYPERLINK("{entry["Verification Link"]}","{entry["Name"]}")\t')
                        else:
                            output.write(f"'{entry['Name']}\t")    
                    except:
                        output.write('\t')
            else:
                output.write(last_modified+' dupe sheet\t')
                for entry in lists:
                    output.write(f'{entry[0][1]}\t')
            output.write('\n')
def mainlist(skiplog=False,size=50,minrank=1):
    lists=[]
    outset={}
    i=date_to_num('2038-01-19')
    prev=[]
    ov_groups={'':''}
    for j in levels:
        if j['OV'] not in ov_groups:
            ov_groups[j['OV']]=set()
    del ov_groups['']
    while True:
        ov_reps={}
        c=0
        temp=[]
        overides=[]
        for j in levels:
            if len(temp)>size+4:
                break
            if date_to_num(j['Date'])<i and j['OV'] not in overides:
                temp.append(j)
                if j['OV']!='':
                    overides.append(j['OV'].removesuffix('*').removesuffix('^'))
                    if '*' not in j['OV'] and '^' not in j['OV']:
                        ov_reps[j['OV']]=j.copy()
                    elif (j['OV'].removesuffix('*').removesuffix('^')) in ov_reps:
                        temp.remove(ov_reps[j['OV'].removesuffix('*').removesuffix('^')])
            elif date_to_num(j['Date'])<i:
                ov_groups[j['OV']].add(j['Name'])
        if len(temp)<minrank:
            break
        for n in range(1,5):
            if len(temp)>size+4-n and date_to_num(temp[-n]['Date'])==i :
                #Tonights biggest loser
                print(size+5-n,list(temp[-n].values()))
        temp=temp[0:size]
        i=max([date_to_num(j['Date']) for j in temp])
        for j in temp:
            if j not in prev:
                c+=1
                outset[j['Name']]=[j['Name'],j['Type'],j['ID'],j['Original ID'],j['Verifier'],j['Rate Status'],str(temp.index(j)+1),j['Date'],num_to_date(i)]
            else:
                outset[j['Name']][6]=str(temp.index(j)+1)
        
        prev=temp.copy()
        temp=[[0,num_to_date(i)]]+temp
        lists.append(temp)
    if skiplog:
        return lists
    with open('output.txt','w') as output:
        for k in range(size+1):
            if 0<k<minrank:
                continue
            if k>0:
                output.write(f'{k}\t')
                for snapshot in lists:
                    if len(snapshot)>k:
                        entry=snapshot[k]
                        entry['Name']=entry['Name']
                        if entry['Showcase Link']not in ['','-']:
                            output.write(f'=HYPERLINK("{entry["Showcase Link"]}","{entry["Name"]}")\t')
                        elif entry['Verification Link']!='':
                            output.write(f'=HYPERLINK("{entry["Verification Link"]}","{entry["Name"]}")\t')
                        else:
                            output.write(f"'{entry['Name']}\t")    
            else:
                output.write(last_modified+'\t')
                for entry in lists:
                    output.write(f'{entry[0][1]}\t')
            output.write('\n')
    with open('log.txt','w') as log:
        log.write('Name\tType\tID\tOriginal ID\tVerifier\tRate Status\tPeak\tDate\tDate of Fall Off\n')
        for entry in outset.values():
            log.write('\t'.join(entry)+'\n')
    print(time.strftime('%Y-%m-%d @ %H:%M:%S UTC\t',time.gmtime()))
    print(last_modified)
    
if __name__=='__main__':

    dupelist()
    mainlist()
