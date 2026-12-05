"""Build the original, dependency-free SVG artwork for this profile."""
from pathlib import Path
from html import escape

ASSETS = Path(__file__).parent / 'assets'
ASSETS.mkdir(exist_ok=True)
PAPER, INK, ACCENT, SOFT = '#f1efe6', '#242824', '#f15732', '#62685e'

def text(x, y, value, size=13, color=INK, font='monospace', extra=''):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{font}" font-size="{size}" {extra}>{escape(value)}</text>'

def svg(body, height, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img"><title>{escape(title)}</title><rect width="1200" height="{height}" fill="{PAPER}"/>{body}</svg>'

body = text(42, 42, 'TP/CJ / ENGINEERING FIELDBOOK', extra='letter-spacing="2"')
body += text(1158, 42, 'KOCHI, INDIA / VOL. 01', extra='text-anchor="end" letter-spacing="2"')
body += f'<path d="M42 64H1158M42 510H1158" stroke="{INK}"/>'
body += text(34, 201, 'THOMAS', 136, font='Arial,Helvetica,sans-serif', extra='font-weight="900" letter-spacing="-8"')
body += text(34, 327, 'PAUL CJ', 136, font='Arial,Helvetica,sans-serif', extra='font-weight="900" letter-spacing="-8"')
body += f'<rect x="43" y="365" width="216" height="28" fill="{ACCENT}"/>'
body += text(55, 384, 'SOFTWARE ENGINEER I', extra='font-weight="bold" letter-spacing="1"')
body += text(42, 442, 'I build the web.', 28, font='Arial,Helvetica,sans-serif')
body += text(42, 477, 'Then ask what else it can do.', 28, font='Arial,Helvetica,sans-serif')
body += '<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#242824" stroke-opacity=".08"/></pattern></defs>'
body += '<g transform="translate(758 95)"><rect width="400" height="382" fill="url(#grid)"/>'
body += f'<path d="M22 62H350V318H100V134H278V246H174V206" stroke="{INK}" fill="none" stroke-width="2"/>'
for x,y,w,label,fill in [(6,25,143,'01 INTERFACE',INK),(215,116,167,'02 SERVICES',ACCENT),(25,299,132,'03 DATA',INK),(130,184,185,'04 INTELLIGENCE',PAPER)]:
    body += f'<rect x="{x}" y="{y}" width="{w}" height="38" fill="{fill}" stroke="{INK}"/>'
    body += text(x+13, y+24, label, 12, PAPER if fill==INK else INK)
body += f'<circle cx="350" cy="318" r="13" fill="{ACCENT}"/><circle cx="350" cy="318" r="24" fill="none" stroke="{ACCENT}"/>'
body += text(400, 379, 'AN IDEA, CONNECTED END TO END.', 10, SOFT, extra='text-anchor="end"')+'</g>'
body += text(42, 545, 'FULL STACK DEVELOPMENT / APPLIED AI', 12)
body += text(1158, 545, 'THOMASPAULCJ.WORK', 12, extra='text-anchor="end"')
(ASSETS/'fieldbook.svg').write_text(svg(body,570,'Thomas Paul CJ — engineering fieldbook'),encoding='utf-8')

body = text(40, 40, 'FOUR WAYS TO CONNECT AN IDEA TO AN OUTCOME', 13, extra='letter-spacing="2"')
body += text(1160,40,'EXPERIMENT INDEX',12,extra='text-anchor="end"')
body += f'<path d="M40 62H1160M40 400H1160M600 62V740" stroke="{INK}"/>'
for i,(x,y,name,caption) in enumerate([(0,64,'Identify.AI','DESCRIPTION / FACIAL SKETCH'),(600,64,'EchoBI','SPREADSHEET / INSIGHT'),(0,402,'Air Dash','GESTURE / FLIGHT'),(600,402,'Will it rain?','FORECAST / ADVICE')]):
    body += f'<g transform="translate({x} {y})">'
    body += text(40,42,f'0{i+1}',16,ACCENT,extra='font-weight="bold"')
    body += text(40,92,name,44,font='Arial,Helvetica,sans-serif',extra='font-weight="bold" letter-spacing="-2"')
    body += text(40,302,caption,12,SOFT,extra='letter-spacing="1"')
    body += f'<g stroke="{INK}" fill="none" stroke-width="2">'
    if i==0:
        body += '<path d="M42 156h120m-120 18h95m-95 18h112M195 177h76m-10-10 10 10-10 10M370 133q-49 2-46 55t46 57q46-4 47-57t-47-55M342 173h16m26 0h16m-29 0-7 28h12m-25 16q20 10 39 0"/>'
        body += f'<path d="M306 188h127" stroke="{ACCENT}" stroke-width="3"/>'
    elif i==1:
        body += '<path d="M42 143h102v102H42zm0 25h102m-102 25h102m-102 25h102m-68-75v102m34-102v102M177 192h55m-10-10 10 10-10 10M271 245h215"/>'
        for bx,h in [(286,42),(324,68),(362,88),(400,115),(438,78)]:
            body += f'<rect x="{bx}" y="{245-h}" width="23" height="{h}" fill="{ACCENT if bx==400 else PAPER}"/>'
    elif i==2:
        body += '<path d="M42 217q68-118 152-29t157-22 164 21" stroke-dasharray="5 7"/><path d="M365 123v43h35v-43M365 260v-49h35v49M475 123v73h35v-73M475 260v-19h35v19"/>'
        body += f'<circle cx="240" cy="208" r="17" fill="{ACCENT}"/><path d="m257 202 14 7-14 6m-28-8q10 12 20 0"/>'
    else:
        body += f'<circle cx="119" cy="169" r="34" fill="{ACCENT}" stroke="{ACCENT}"/>'
        body += '<path d="M59 222a27 27 0 0 1 8-52q15-45 58-28 24-23 47 3 39 1 36 37 28 18 9 40z" fill="#f1efe6"/><path d="m87 238-5 12m36-12-5 12m36-12-5 12M258 185h54m-10-10 10 10-10 10M354 141h161v111H354zm0 29h161m-117-44v29m62-29v29m-80 51 15 15 29-34"/>'
    body += '</g></g>'
(ASSETS/'experiments.svg').write_text(svg(body,740,'Experiment index: Identify.AI, EchoBI, Air Dash and Will it rain'),encoding='utf-8')
