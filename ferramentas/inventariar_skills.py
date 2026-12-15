import os,re,json,sys,glob
home=os.path.expanduser('~')
roots={'claude':home+'/.claude/skills','codex':home+'/.codex/skills','agents':home+'/.agents/skills'}
inv={}
gh=re.compile(r'https?://github\.com/[\w.-]+/[\w.-]+')
for k,r in roots.items():
    if not os.path.isdir(r): continue
    for n in sorted(os.listdir(r)):
        p=os.path.join(r,n); sk=os.path.join(p,'SKILL.md')
        if not os.path.isfile(sk): continue
        t=open(sk,encoding='utf-8',errors='ignore').read()
        fm=re.match(r'---\n(.*?)\n---',t,re.S); fm=fm.group(1) if fm else ''
        desc=re.search(r'^description:\s*(.*)$',fm,re.M); lic=re.search(r'^license:\s*(.*)$',fm,re.M)
        e=inv.setdefault(n,{'name':n,'where':[],'desc':(desc.group(1).strip(' "\'>|') if desc else '')[:300],'license':lic.group(1).strip() if lic else '','files':[],'urls':set(),'lang_pt':False})
        e['where'].append(k)
        files=os.listdir(p); e['files']=files
        for f in files:
            if re.match(r'(?i)licen',f) and not e['license']: e['license']='LICENSE file'
        for f in ['SKILL.md','README.md','SOURCE.md','ORIGEM.md','USO-LOCAL.md','metadata.json','_meta.json']:
            fp=os.path.join(p,f)
            if os.path.isfile(fp):
                e['urls'].update(gh.findall(open(fp,encoding='utf-8',errors='ignore').read()))
        if os.path.isdir(os.path.join(p,'.git')):
            c=open(os.path.join(p,'.git','config'),errors='ignore').read(); e['urls'].update(gh.findall(c))
        e['lang_pt']=e['lang_pt'] or bool(re.search(r'\b(você|não|vídeo|ação|para o|quando)\b',t[:3000]))
for e in inv.values(): e['urls']=sorted(e['urls'])
json.dump(list(inv.values()),open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(inv), 'with urls', sum(1 for e in inv.values() if e['urls']), 'pt', sum(1 for e in inv.values() if e['lang_pt']))
