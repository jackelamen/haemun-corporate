# Builds the Korean pages in ko/ from the English pages, using the translations in ko.py.
# Run from anywhere: python3 tools/i18n/build_ko.py
# English pages that do not have the language switcher yet get it added first.
import re,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from ko import T,RAW
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+os.sep
SITE='https://haemun-corporate.vercel.app'
pages={'index.html':'/','approach.html':'/approach','services.html':'/services','about.html':'/about','ceo-message.html':'/ceo-message','contact.html':'/contact'}
def kop(p): return '/ko' if p=='/' else '/ko'+p
def switcher(p,lang):
    en_cur=' aria-current="true"' if lang=='en' else ''
    ko_cur=' aria-current="true"' if lang=='ko' else ''
    label='Language' if lang=='en' else '언어'
    return (f'<div class="lang" role="group" aria-label="{label}">'
            f'<a href="{p}" hreflang="en" lang="en" data-lang="en"{en_cur}>EN</a>'
            f'<a href="{kop(p)}" hreflang="ko" lang="ko" data-lang="ko"{ko_cur}>한국어</a></div>')
COOKIE="  document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){document.cookie='lang='+a.getAttribute('data-lang')+';path=/;max-age=31536000;samesite=lax'})});\n"
OLD_ACTIONS='    <a href="/contact" class="btn btn-ink">Book a discovery meeting</a>\n    <button class="menu-toggle" id="menuToggle" aria-expanded="false" aria-controls="menu">Menu</button>\n'
for f,p in pages.items():
    s=open(root+f).read()
    if 'class="lang"' not in s:
        assert OLD_ACTIONS in s,f
        s=s.replace(OLD_ACTIONS,'    <div class="nav-actions">\n      '+switcher(p,'en')+'\n      <a href="/contact" class="btn btn-ink">Book a discovery meeting</a>\n      <button class="menu-toggle" id="menuToggle" aria-expanded="false" aria-controls="menu">Menu</button>\n    </div>\n')
        alt=(f'<link rel="alternate" hreflang="en" href="{SITE}{p}">\n<link rel="alternate" hreflang="ko" href="{SITE}{kop(p)}">\n<link rel="alternate" hreflang="x-default" href="{SITE}{p}">\n')
        s=re.sub(r'(<link rel="stylesheet" href="assets/site\.css)',alt.replace('\\','\\\\')+r'\1',s,count=1)
        s=s.replace('family=IBM+Plex+Sans+KR:wght@300;500&','family=IBM+Plex+Sans+KR:wght@300;400;500&')
        s=s.replace("  document.getElementById('yr').textContent=new Date().getFullYear();\n","  document.getElementById('yr').textContent=new Date().getFullYear();\n"+COOKIE,1)
        assert COOKIE in s,f
        open(root+f,'w').write(s)
    # ---- Korean page ----
    k=s
    for a,b in RAW:
        if a in k: k=k.replace(a,b)
    SIG='<div class="signature" aria-hidden="true">Jungwoo Song</div>'
    k=k.replace(SIG,'@@SIG@@')
    def node(m):
        txt=m.group(1); st=txt.strip()
        if st in T:
            lead=txt[:len(txt)-len(txt.lstrip())]; trail=txt[len(txt.rstrip()):]
            return '>'+lead+T[st]+trail+'<'
        return m.group(0)
    k=re.sub(r'>([^<>]+)<',node,k)
    k=re.sub(r'\b(content|alt|aria-label)="([^"]*)"',lambda m:f'{m.group(1)}="{T.get(m.group(2),m.group(2))}"',k)
    k=k.replace('@@SIG@@',SIG)
    k=k.replace('<html lang="en">','<html lang="ko">',1)
    k=re.sub(r'\b(src|href)="assets/',r'\1="/assets/',k)
    k=re.sub(r'href="/(approach|services|about|ceo-message|contact)"',r'href="/ko/\1"',k)
    k=k.replace('href="/"','href="/ko"')
    k=re.sub(r'<div class="lang".*?</div>',switcher(p,'ko'),k,count=1,flags=re.S)
    k=k.replace("t.textContent='Menu'","t.textContent='메뉴'").replace("t.textContent=o?'Close':'Menu'","t.textContent=o?'닫기':'메뉴'")
    k=k.replace('<meta property="og:type" content="website">','<meta property="og:type" content="website">\n<meta property="og:locale" content="ko_KR">')
    os.makedirs(root+'ko',exist_ok=True)
    open(root+'ko/'+f,'w').write(k)
print('built')
