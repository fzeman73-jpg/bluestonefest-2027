import base64
R='/home/claude/bluestonefest-2027/assets'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
fonts=open('/home/claude/motion/final/fonts.css').read(); logo=b(R+'/logo.svg')
BASE=f'''{fonts}
html,body{{margin:0;background:#00051f}}
#c{{position:relative;width:1080px;height:1350px;overflow:hidden;background:radial-gradient(900px 700px at 15% 0%,#12308f55,transparent 70%),radial-gradient(800px 700px at 100% 100%,#e3951422,transparent 70%),#00072b;font-family:"MR";color:#fff}}
.el{{position:absolute}} #logo{{left:64px;top:56px;width:250px}}
#tag{{right:64px;top:90px;text-align:right;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:22px;color:#e39514;line-height:1.5}}
#tag b{{display:block;color:#fff;font-family:"AB";font-weight:400;letter-spacing:0;font-size:50px;line-height:1.05}}
.ab{{font-family:"AB";text-transform:uppercase;line-height:.95}} .g{{color:#e39514}}
'''
HEAD=f'<img class="el" id="logo" src="data:image/svg+xml;base64,{logo}">'
TAG='<div class="el" id="tag">Sobota<b>10. 7. 2027</b>Kamenice u Prahy</div>'
# 1) diar
open('p1.html','w').write(f'''<!doctype html><meta charset="utf-8"><style>{BASE}
#k{{left:68px;top:300px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:28px;color:#e39514}}
#h{{left:64px;top:350px;font-size:112px}}
#leaf{{left:64px;top:610px;width:952px;height:430px;background:#f3ece1;color:#000a3d;border-radius:26px;box-shadow:0 30px 70px rgba(0,0,0,.55);transform:rotate(-1.5deg)}}
#leaf .top{{position:absolute;left:0;right:0;top:0;height:92px;background:#e39514;border-radius:26px 26px 0 0;font-weight:800;letter-spacing:.24em;text-transform:uppercase;font-size:30px;line-height:92px;padding-left:48px;color:#000a3d}}
#leaf .ring{{position:absolute;top:-22px;width:22px;height:60px;border-radius:11px;background:#00072b;box-shadow:inset 0 0 0 5px #5d6479}}
#leaf .d{{position:absolute;left:48px;top:128px;font-size:150px}}
#leaf .t{{position:absolute;left:52px;top:290px;font-weight:800;font-size:34px;line-height:1.3}}
#leaf .t small{{display:block;font-weight:700;font-size:27px;color:#9a5d00}}
#leaf .ck{{position:absolute;right:52px;top:150px;width:150px;height:150px;border-radius:50%;border:10px solid #e39514;transform:rotate(8deg)}}
#leaf .ck:after{{content:"";position:absolute;left:38px;top:20px;width:52px;height:86px;border:solid #e39514;border-width:0 16px 16px 0;transform:rotate(42deg)}}
#n{{left:68px;top:1072px;font-family:"AB";text-transform:uppercase;font-size:50px;line-height:1.1}}
#s{{left:68px;top:1140px;font-weight:700;font-size:30px;color:#f3ece1}}
#btn{{left:64px;bottom:56px;background:#e39514;color:#000a3d;font-family:"AB";text-transform:uppercase;font-size:40px;padding:22px 34px;border-radius:999px;line-height:1;white-space:nowrap}}
#btn small{{font-family:"MR";font-weight:800;text-transform:none;font-size:23px;margin-left:10px}}
#web{{right:64px;bottom:66px;font-weight:800;font-size:27px;color:#f3ece1;text-align:right;line-height:1.35}} #web small{{display:block;font-weight:700;font-size:22px;color:#e39514}}
</style><div id="c">{HEAD}{TAG}
<div class="el" id="k">Nový rok · nový diář</div>
<div class="el ab" id="h">První zápis<br><span class="g">máme za tebe</span></div>
<div class="el" id="leaf"><div class="top">Červenec 2027 · sobota</div>
<i class="ring" style="left:150px"></i><i class="ring" style="left:460px"></i><i class="ring" style="left:770px"></i>
<div class="d ab">10. 7.</div><div class="t">Bluestone Fest<small>park Dvorská niva · Kamenice u Prahy · 14:00–24:00</small></div><div class="ck"></div></div>
<div class="el" id="n">Dan Bárta <span class="g">·</span> Aneta Langerová</div>
<div class="el" id="s">7 kapel · 2 scény · 10 hodin hudby</div>
<div class="el" id="btn">1 199 Kč<small>+ poplatek GoOut</small></div>
<div class="el" id="web">děti do 10 let zdarma<small>bluestonefest.cz</small></div></div>''')
# 2) karusel
S=[('300','Takhle to vypadalo','loni','Park, pódium a plno lidí'),('224',None,None,'Na pódiu'),('090',None,None,'Program pro děti pod stanem'),('474',None,None,'A večer světla')]
for i,(n,h1,h2,cap) in enumerate(S,1):
    last=i==len(S)
    top=f'<div class="el ab" style="left:64px;top:240px;font-size:58px;white-space:nowrap">{h1} <span class="g">{h2}</span></div>' if h1 else ''
    bot=('<div class="el ab" style="left:64px;top:1150px;font-size:54px">Letos <span class="g">10. 7. 2027</span></div><div class="el" style="left:66px;top:1218px;font-weight:700;font-size:30px;color:#f3ece1">druhá scéna · program až do půlnoci · Kamenice u Prahy</div>' if last else
         '<div class="el" style="left:66px;top:1190px;font-weight:700;font-size:28px;color:#e39514;letter-spacing:.14em;text-transform:uppercase">Bluestone Fest · 10. 7. 2027 · Kamenice u Prahy</div>')
    open(f'p2-{i}.html','w').write(f'''<!doctype html><meta charset="utf-8"><style>{BASE}
#ph{{left:0;top:340px;width:1080px;height:720px;background:url(data:image/jpeg;base64,{b(R+'/foto2026/'+n+'.jpg')}) center/cover}}
#cap{{left:66px;top:1086px;font-weight:800;font-size:36px}} #cr{{right:64px;top:1096px;font-weight:700;font-size:22px;color:#aeb4c6}}
#nr{{right:64px;top:250px;font-weight:800;font-size:24px;letter-spacing:.2em;color:#e39514}}
</style><div id="c">{HEAD}{TAG}{top}<div class="el" id="ph"></div>
<div class="el" id="cap">{cap}</div><div class="el" id="cr">Foto: Bluestone Fest 2026</div>{bot}</div>''')
