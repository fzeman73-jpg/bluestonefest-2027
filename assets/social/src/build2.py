import base64
R='/home/claude/bluestonefest-2027/assets'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
fonts=open('/home/claude/motion/final/fonts.css').read(); logo=b(R+'/logo.svg')
img=lambda p:f"url(data:image/jpeg;base64,{b(R+'/'+p)})"
BASE=f'''{fonts}
html,body{{margin:0;background:#00051f}}
#c{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#00072b;font-family:"MR";color:#fff}}
.el{{position:absolute}} #hd{{left:0;top:0;width:1080px;height:214px;background:linear-gradient(180deg,#00072b,#000a3d);z-index:5}}
#logo{{left:64px;top:56px;width:250px;z-index:6}}
#tag{{right:64px;top:90px;text-align:right;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:22px;color:#e39514;line-height:1.5;z-index:6}}
#tag b{{display:block;color:#fff;font-family:"AB";font-weight:400;letter-spacing:0;font-size:50px;line-height:1.05}}
#bd{{left:0;top:214px;width:1080px;height:1136px;overflow:hidden}}
.ab{{font-family:"AB";text-transform:uppercase;line-height:.96}} .g{{color:#e39514}} .n{{color:#000a3d}}
.k{{left:68px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:28px}}
.sub{{left:68px;font-weight:700;font-size:32px;line-height:1.35}}
.ghost{{right:40px;font-family:"AB";font-size:300px;line-height:1;opacity:.13}}
.pill{{left:64px;bottom:56px;background:#e39514;color:#000a3d;font-family:"AB";text-transform:uppercase;font-size:40px;padding:22px 34px;border-radius:999px;line-height:1;white-space:nowrap}}
.pill small{{font-family:"MR";font-weight:800;text-transform:none;font-size:23px;margin-left:10px}}
.pilln{{background:#000a3d;color:#fff}}
.ft{{right:64px;bottom:66px;font-weight:800;font-size:27px;text-align:right;line-height:1.35}} .ft small{{display:block;font-weight:700;font-size:22px}}
'''
HEAD=f'<div class="el" id="hd"></div><img class="el" id="logo" src="data:image/svg+xml;base64,{logo}"><div class="el" id="tag">Sobota<b>10. 7. 2027</b>Kamenice u Prahy</div>'
BG={'navy':'radial-gradient(900px 700px at 15% 0%,#12308f66,transparent 70%),radial-gradient(800px 700px at 100% 100%,#e3951433,transparent 70%),#00072b',
    'orange':'radial-gradient(120% 90% at 85% 10%,#f3b23f 0%,#e39514 45%,#8a5400 100%)',
    'sand':'radial-gradient(900px 700px at 90% 0%,#fff 0%,transparent 60%),#f3ece1',
    'terra':'radial-gradient(900px 800px at 90% 10%,#c2452a 0%,transparent 65%),radial-gradient(700px 700px at 0% 100%,#e3951455,transparent 70%),#1a0d2e',
    'green':'radial-gradient(900px 800px at 85% 5%,#1f7a55 0%,transparent 65%),radial-gradient(700px 700px at 0% 100%,#12308f66,transparent 70%),#00101f'}
def page(name,bg,body,css=''):
    open(f'h-{name}.html','w').write(f'<!doctype html><meta charset="utf-8"><style>{BASE}#bd{{background:{bg}}}{css}</style><div id="c">{HEAD}<div class="el" id="bd">{body}</div></div>')
PILL='<div class="el pill">1 199 Kč<small>+ poplatek GoOut</small></div>'
def artist(name,bg,kick,time,lines,sub,dark=True,fs=120,foot='Park stage'):
    tc='#fff' if dark else '#000a3d'; kc='#e39514' if dark else '#000a3d'
    hl=''.join(f'<div>{l}</div>' for l in lines)
    pill=PILL if dark else '<div class="el pill pilln">1 199 Kč<small>+ poplatek GoOut</small></div>'
    page(name,bg,f'''<div class="el ghost" style="top:20px;color:{tc}">{time}</div>
<div class="el k" style="top:330px;color:{kc}">{kick}</div>
<div class="el ab" style="left:64px;top:384px;font-size:{fs}px;color:{tc};white-space:nowrap">{hl}</div>
<div class="el sub" style="bottom:210px;color:{tc}">{sub}</div>{pill}
<div class="el ft" style="color:{tc}">{foot} · {time}<small style="color:{kc}">bluestonefest.cz</small></div>''')
artist('0114-barta',f"linear-gradient(rgba(0,7,43,.55),rgba(0,7,43,.92)),{img('img/223.jpg')} center/cover",'Hlavní hvězda večera','22:00',['Dan Bárta','<span class="g">&amp; Ota Balage</span>','<span class="g">Rock Orchestra</span>'],'Závěrečný koncert festivalu.<br>Letní noc v parku až do půlnoci.',fs=96)
artist('0121-langerova',BG['orange'],'Odpoledne na Park stage','16:00',['Aneta','Langerová'],'Stihneš ji i s dětmi.<br>Děti do 10 let mají vstup zdarma.',dark=False,fs=132)
artist('0202-pielcanela',BG['terra'],'Z Marseille do Kamenice','20:00',['Piel Canela','<span class="g">Marseille</span>'],'Kapela kolem zpěvačky Elisabet Gomez.<br>Podvečer v parku s hosty z Francie.',fs=124)
artist('0223-panlynx',BG['green'],'Festival otevře','14:00',['Pan Lynx'],'Michal Skořepa, bývalý frontman kapely Stroy<br>a producent desek Kabátu a Wohnoutu.',fs=170)
# 0119 jak k nam
page('0119-jak-k-nam',BG['navy'],f'''<div class="el k g" style="top:44px">Jak se k nám dostat</div>
<div class="el ab" style="left:64px;top:92px;font-size:84px">Kamenice<br><span class="g">není za horami</span></div>
<div class="el" style="left:64px;top:290px;width:460px"><div class="ab g" style="font-size:40px">Autem</div><div style="font-weight:700;font-size:28px;line-height:1.35;margin-top:10px">Z Chodova asi 22 minut po silnici 603 směr Benešov. Parkování blízko areálu.</div></div>
<div class="el" style="left:556px;top:290px;width:460px"><div class="ab g" style="font-size:40px">MHD</div><div style="font-weight:700;font-size:28px;line-height:1.35;margin-top:10px">Metrem C na Budějovickou, pak autobus 339 na zastávku Kamenice, Kult. dům.</div></div>
<div class="el" style="left:64px;top:520px;width:952px;height:512px;border-radius:22px;background:{img('img/mapa.jpg')} top center/100% auto;box-shadow:0 24px 60px rgba(0,0,0,.5)"></div>
<div class="el" style="left:68px;top:1052px;font-weight:700;font-size:22px;color:#aeb4c6">Plánek areálu · park Dvorská niva</div>''')
# 0126 otazka
page('0126-otazka',BG['sand'],'''<div class="el k n" style="top:120px;color:#9a5d00">Otázka na dnešek</div>
<div class="el ab n" style="left:64px;top:180px;font-size:118px">Na jakém<br>koncertě<br>jsi byl<br><span style="color:#c97f0a">úplně poprvé?</span></div>
<div class="el sub n" style="top:800px;font-size:38px">A kolik ti bylo?<br>Napiš do komentářů.</div>
<div class="el ab" style="right:50px;bottom:10px;font-size:420px;color:#000a3d;opacity:.07;line-height:1">?</div>
<div class="el sub n" style="bottom:60px;font-size:28px;color:#5d6479">Bluestone Fest · 7 kapel · 2 scény · 10 hodin hudby</div>''')
# 0128 kdo uz hral
page('0128-kdo-uz-hral',f"linear-gradient(rgba(0,7,43,.82),rgba(0,7,43,.94)),{img('foto2026/300.jpg')} center/cover",'''<div class="el k g" style="top:70px">Na Bluestone Festu už hráli</div>
<div class="el ab" style="left:64px;top:128px;font-size:68px;line-height:1.14">Buty<br><span class="g">Mucha</span><br>The Primitives Group<br><span class="g">Igor Orozovič</span><br>David Koller<br><span class="g">Prago Union</span></div>
<div class="el sub" style="top:740px;color:#f3ece1">Třetí ročník přidává druhou scénu<br>a program až do půlnoci.</div>
<div class="el ab" style="left:64px;bottom:70px;font-size:54px">Koho chceš <span class="g">příště?</span></div>''','.ab{white-space:nowrap}')
# 0204 program
row=lambda t,n,hl=False:f'<div style="display:flex;align-items:baseline;gap:22px;margin-bottom:{26}px"><span class="ab g" style="font-size:44px;width:150px;flex:none">{t}</span><span style="font-weight:800;font-size:{38 if hl else 34}px;line-height:1.15;{"color:#fff" if hl else "color:#f3ece1"}">{n}</span></div>'
page('0204-program',BG['navy'],f'''<div class="el k g" style="top:40px">Jedna sobota · dvě scény · deset hodin hudby</div>
<div class="el ab" style="left:64px;top:86px;font-size:64px">Park stage</div>
<div class="el" style="left:64px;top:176px;width:960px">{row('14:00','Pan Lynx')}{row('16:00','Aneta Langerová',1)}{row('18:00','František Zeman Band')}{row('20:00','Piel Canela Marseille')}{row('22:00','Dan Bárta &amp; Ota Balage Rock Orchestra',1)}</div>
<div class="el" style="left:64px;top:610px;width:952px;height:3px;background:#e3951455"></div>
<div class="el ab" style="left:64px;top:640px;font-size:64px">Šapito stage</div>
<div class="el" style="left:64px;top:730px;width:960px">{row('15:00','Pohádka pro děti')}{row('17:00','Mikuláš Tichý')}{row('19:00','Akustický host · brzy prozradíme')}{row('21:00','Mikuláš Tichý')}</div>
<div class="el sub" style="bottom:56px;font-size:28px;color:#e39514">Ulož si to, ať 10. 7. víš, kdy být u pódia.</div>''')
# 0209 valentyn
tk=lambda rot,x,y:f'''<div class="el" style="left:{x}px;top:{y}px;width:640px;height:250px;background:#f3ece1;color:#000a3d;border-radius:22px;box-shadow:0 30px 70px rgba(0,0,0,.55);transform:rotate({rot}deg)">
<div style="position:absolute;left:36px;top:30px;font-weight:800;letter-spacing:.2em;font-size:20px;text-transform:uppercase;color:#b06f08">Vstupenka · 10. 7. 2027</div>
<div class="ab" style="position:absolute;left:36px;top:70px;font-size:56px">Bluestone<br>Fest</div>
<div style="position:absolute;right:36px;top:60px;font-size:110px;line-height:1;color:#c2452a">♥</div>
<div style="position:absolute;left:36px;bottom:26px;font-weight:700;font-size:22px">Dan Bárta · Aneta Langerová · Kamenice u Prahy</div></div>'''
page('0209-valentyn',BG['terra'],f'''<div class="el k g" style="top:60px">Valentýn · 14. 2.</div>
<div class="el ab" style="left:64px;top:112px;font-size:104px">Kytka vydrží<br>týden.<br><span class="g">Tenhle večer<br>déle.</span></div>
{tk(-5,90,560)}{tk(4,350,690)}
<div class="el pill" style="bottom:56px">2 × 1 199 Kč<small>+ poplatek GoOut</small></div>
<div class="el ft">dvě vstupenky<small class="g">bluestonefest.cz</small></div>''')
# 0218 rodiny
li=lambda a,c:f'<div style="display:flex;gap:20px;align-items:baseline;margin-bottom:18px"><span class="ab g" style="font-size:38px;width:230px;flex:none">{a}</span><span style="font-weight:700;font-size:30px;line-height:1.25">{c}</span></div>'
page('0218-rodiny',BG['navy'],f'''<div class="el" style="left:0;top:0;width:1080px;height:560px;background:linear-gradient(rgba(0,7,43,0) 55%,#00072b),{img('foto2026/090.jpg')} center 60%/cover"></div>
<div class="el" style="right:64px;top:20px;font-weight:700;font-size:20px;color:#dfe3ee">Foto: Bluestone Fest 2026</div>
<div class="el k g" style="top:560px">Festival pro celou rodinu</div>
<div class="el ab" style="left:64px;top:606px;font-size:76px">Odpoledne dětem,<br><span class="g">večer rodičům</span></div>
<div class="el" style="left:64px;top:790px;width:960px">{li('15:00','pohádka Kulatého divadla matky Barbory')}{li('Zdarma','děti do 10 let')}{li('490 Kč','děti 10–15 let, + poplatek GoOut')}{li('2 990 Kč','rodinné: 2 dospělí + 2 děti 10–15 let, + poplatek GoOut')}</div>''')
# 0225 s kym
page('0225-s-kym',BG['sand'],'''<div class="el k" style="top:120px;color:#9a5d00">Sobota 10. 7. 2027 · Kamenice u Prahy</div>
<div class="el ab n" style="left:64px;top:180px;font-size:122px">Na festival<br>se nejezdí<br>sám.</div>
<div class="el ab" style="left:64px;top:590px;font-size:84px;color:#c97f0a">Označ, s kým<br>pojedeš.</div>
<div class="el" style="left:64px;top:810px;font-size:150px;letter-spacing:10px;color:#000a3d">@ + @</div>
<div class="el sub n" style="bottom:60px;font-size:30px;color:#5d6479">7 kapel · 2 scény · 10 hodin hudby</div>''')
# video overlays (transparent 720x1280)
def ov(name,k,h,s):
    open(f'o-{name}.html','w').write(f'''<!doctype html><meta charset="utf-8"><style>{fonts}html,body{{margin:0;background:transparent}}
#c{{position:relative;width:720px;height:1280px;font-family:"MR";color:#fff;background:linear-gradient(180deg,rgba(0,7,43,.75) 0,rgba(0,7,43,0) 22%,rgba(0,7,43,0) 55%,rgba(0,7,43,.9) 86%)}}
.el{{position:absolute}}</style><div id="c"><img class="el" style="left:40px;top:150px;width:180px" src="data:image/svg+xml;base64,{logo}">
<div class="el" style="left:42px;bottom:420px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;font-size:21px;color:#e39514">{k}</div>
<div class="el" style="left:40px;bottom:270px;font-family:AB;text-transform:uppercase;font-size:58px;line-height:1">{h}</div>
<div class="el" style="left:42px;bottom:215px;font-weight:800;font-size:26px">{s}</div>
<div class="el" style="right:40px;top:170px;font-weight:700;font-size:17px;color:#dfe3ee">Bluestone Fest 2026</div></div>''')
ov('0112','Bluestone Fest · 10. 7. 2027','Za půl roku<br><span style="color:#e39514">touhle dobou</span>','Kamenice u Prahy · park Dvorská niva')
ov('0211','Takhle to vypadalo loni','Letos až<br><span style="color:#e39514">do půlnoci</span>','10. 7. 2027 · Kamenice u Prahy')
ov('0216','Park stage · 18:00','František<br><span style="color:#e39514">Zeman Band</span>','10. 7. 2027 · Kamenice u Prahy')
