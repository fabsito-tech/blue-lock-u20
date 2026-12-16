"""Generate original lightweight pixel footballers and atlas sheets for Phaser 3."""
from PIL import Image, ImageDraw
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'src/assets/players';OUT.mkdir(parents=True,exist_ok=True)
ANIMS=['idle','walking','running','sprinting','jumping','landing','shooting','passing','dribbling','tackling','defending','turning','celebrating','falling','special']
W,H,F=32,48,4
CAST=[('Isagi',0x24B7E5,0x172A52,0xE9B28B,'spiky',0x194B84,0xF0F5FA,11),('Rin',0x274D9B,0x101D39,0xE9B28B,'fringe',0x172A52,0xF8F9FF,10),('Bachira',0xF2D44B,0x141820,0xD6A77D,'wild',0x161A28,0xF5E9D7,8),('Nagi',0xE7E8F2,0xD8D9E4,0xEFC5A2,'messy',0x263451,0xF4F6FF,7),('Barou',0x202635,0x17191D,0x9B5541,'mane',0x161820,0xE9443E,13),('Shidou',0xEF82B1,0xD4C1B0,0xEDB895,'long',0x1B2130,0xF7F2F0,9),('Sae',0xC83C52,0x263238,0xE3AE88,'side',0x8F1F38,0xF6F4EF,6),('Chigiri',0xEC6293,0xC84275,0xF2C9A6,'long',0x172852,0xF7E6ED,4),('Kaiser',0xE5C34B,0xE3C45A,0xF0C8A2,'crown',0x203C74,0xF9F4DC,9),('Reo',0x8C61D4,0x7944B9,0xD6AC89,'short',0x352561,0xF4F1FA,14),('Hiori',0x7CCED3,0x83D2D6,0xEBC7A4,'fringe',0x183B62,0xF2FBFC,16),('Karasu',0x232833,0x17212E,0xD9AC88,'spiky',0x151D2A,0xE9EFF7,18),('Kunigami',0xE7A04B,0xDA8438,0xE5B28C,'short',0x783526,0xF5F2E7,5),('Gagamaru',0xD7D7C4,0xD9D7C4,0xD3A27C,'wild',0x25352F,0xF2F4EC,1),('Yukimiya',0x263D68,0x233858,0xE7B991,'side',0x172541,0xF4F4F1,15),('Loki',0x86D7F0,0x77CBE4,0xA66D51,'short',0x28466E,0xF6F7FA,7),('Aiku',0x298A64,0x223D36,0xBA8461,'short',0x153F30,0xF5F0DF,2),('Ness',0xD84B63,0xD94C68,0xE4BC99,'fringe',0x742A49,0xF5E8EA,8),('Lorenzo',0xD6B765,0xD6B465,0xC69A79,'wild',0x274A42,0xF2EADA,3),('Noel Noa',0xEAE9E1,0xBDB8AA,0xE2B28D,'short',0x20252D,0xF9F8EF,9),('Julian Loki',0x7ACAE0,0x64BBD8,0xB87855,'spiky',0x223A62,0xF5F6F4,11),('Alexis Ness',0xD65070,0xD94C68,0xE2B991,'side',0x772641,0xF4E7E8,8),('Don Lorenzo',0xD2B461,0xB9A357,0xC89B7B,'mane',0x29443C,0xF2EADA,3)]
COUNTRIES={'JPN':(0x2B83C4,0xD53D4D,0xE7B997),'ARG':(0x82BDE7,0xF5F2E8,0xD4A078),'BRA':(0xE9D541,0x22884D,0xB87551),'FRA':(0x274A99,0xE8E7E3,0xD9AB85),'GER':(0x252A34,0xD3AD36,0xE9BC96),'ENG':(0x345CA3,0xE6E9EF,0xE1B78F),'ESP':(0xC93F38,0xE9C647,0xC9906C),'ITA':(0x3476A4,0xF1F1EC,0xD7AA84)}
HAIRS=[0x201E28,0x61422E,0xA8A19B,0xD3B558,0x70394A,0x433252,0xA54A32,0x263847];STYLES=['short','spiky','fringe','side','messy','wild','crown','long']
def rgba(c):return ((c>>16)&255,(c>>8)&255,c&255,255)
def paint(draw,x,y,fr,anim,shirt,hair,skin,style,shorts,boot,no):
    phase=[0,1,0,-1][fr];action=anim in ('running','sprinting','walking','dribbling');kick=anim in ('shooting','passing') and fr>=2;fall=anim in ('falling','tackling');jump=anim=='jumping';off=-3 if jump else (2 if anim=='falling' else 0);cx=x+16;y+=off;sw=phase*(3 if anim in ('running','sprinting') else 2) if action else (4 if anim in ('special','celebrating') else 0)
    draw.rectangle((cx-8,y+42,cx+7,y+44),fill=(25,38,35,255))
    if kick:
        draw.line((cx-2,y+31,cx+5,y+39,cx+12,y+42),fill=skin,width=4);draw.rectangle((cx+9,y+41,cx+15,y+44),fill=boot);draw.line((cx+2,y+32,cx+1,y+39),fill=skin,width=3);draw.rectangle((cx-1,y+39,cx+4,y+43),fill=boot)
    elif fall:
        draw.line((cx-3,y+30,cx-9,y+37,cx-10,y+41),fill=skin,width=4);draw.rectangle((cx-14,y+40,cx-8,y+44),fill=boot);draw.line((cx+3,y+30,cx+8,y+37,cx+9,y+41),fill=skin,width=4);draw.rectangle((cx+7,y+40,cx+14,y+44),fill=boot)
    else:
        l1=cx-3+(sw if action else 0);l2=cx+3-(sw if action else 0)
        if jump:l1-=2;l2+=2
        draw.line((l1,y+29,l1+sw//2,y+38,l1+sw//2-1,y+42),fill=skin,width=3);draw.line((l2,y+29,l2-sw//2,y+38,l2-sw//2+1,y+42),fill=skin,width=3);draw.line((l1-1,y+34,l1+2,y+34),fill=shorts,width=4);draw.line((l2-1,y+34,l2+2,y+34),fill=shorts,width=4);draw.rectangle((l1-3+sw//2,y+41,l1+2+sw//2,y+44),fill=boot);draw.rectangle((l2-3-sw//2,y+41,l2+2-sw//2,y+44),fill=boot)
    draw.line((cx-6,y+14,cx-9-sw,y+20,cx-8-sw,y+26),fill=shirt,width=4);draw.rectangle((cx-10-sw,y+25,cx-7-sw,y+28),fill=skin);draw.line((cx+6,y+14,cx+9+sw,y+20,cx+8+sw,y+26),fill=shirt,width=4);draw.rectangle((cx+7+sw,y+25,cx+10+sw,y+28),fill=skin)
    draw.rectangle((cx-2,y+10,cx+2,y+14),fill=skin);draw.polygon([(cx-5,y+12),(cx+5,y+12),(cx+7,y+27),(cx+4,y+31),(cx-5,y+31),(cx-7,y+27)],fill=shirt);draw.line((cx,y+13,cx,y+29),fill=(225,238,245,255));draw.rectangle((cx-5,y+29,cx+5,y+34),fill=shorts);draw.rectangle((cx-1,y+15,cx+1,y+17),fill=(246,246,238,255));draw.text((cx-2,y+20),str(no),fill=(255,255,255,255))
    hy=y+3;draw.rectangle((cx-5,hy+1,cx+5,hy+9),fill=skin);draw.rectangle((cx-7,hy+3,cx-5,hy+6),fill=skin);draw.rectangle((cx+5,hy+3,cx+7,hy+6),fill=skin);draw.rectangle((cx-2,hy+4,cx-1,hy+5),fill=(25,31,40,255));draw.rectangle((cx+2,hy+4,cx+3,hy+5),fill=(25,31,40,255));draw.line((cx+1,hy+7,cx+3,hy+7),fill=(111,58,54,255));draw.rectangle((cx-6,hy-1,cx+6,hy+2),fill=hair);draw.rectangle((cx-5,hy-3,cx+4,hy-1),fill=hair)
    shapes={'spiky':[(cx-6,hy),(cx-9,hy-4),(cx-4,hy-3),(cx-2,hy-7),(cx+1,hy-3),(cx+5,hy-6),(cx+5,hy-2),(cx+8,hy-3),(cx+6,hy+2)],'wild':[(cx-6,hy),(cx-8,hy-5),(cx-4,hy-4),(cx-2,hy-8),(cx,hy-4),(cx+4,hy-7),(cx+7,hy-2),(cx+6,hy+2)],'crown':[(cx-6,hy+1),(cx-5,hy-4),(cx-2,hy-2),(cx,hy-7),(cx+2,hy-2),(cx+6,hy-5),(cx+7,hy+2)],'messy':[(cx-6,hy),(cx-7,hy-5),(cx-3,hy-3),(cx-1,hy-7),(cx+2,hy-4),(cx+5,hy-6),(cx+7,hy),(cx+3,hy+2)],'mane':[(cx-6,hy),(cx-9,hy-4),(cx-6,hy-7),(cx-2,hy-5),(cx,hy-9),(cx+3,hy-6),(cx+8,hy-5),(cx+7,hy+2)]}
    if style in shapes:draw.polygon(shapes[style],fill=hair)
    elif style=='long':draw.rectangle((cx-7,hy,cx-5,hy+10),fill=hair);draw.rectangle((cx+5,hy,cx+7,hy+10),fill=hair);draw.polygon([(cx-6,hy),(cx-4,hy-4),(cx+4,hy-3),(cx+7,hy+1),(cx+2,hy+2)],fill=hair)
    elif style=='fringe':draw.polygon([(cx-6,hy),(cx-4,hy-4),(cx+5,hy-3),(cx+7,hy+1),(cx+3,hy+5),(cx+1,hy+1),(cx-1,hy+4),(cx-3,hy+1)],fill=hair)
    elif style=='side':draw.polygon([(cx-6,hy),(cx-3,hy-5),(cx+4,hy-3),(cx+7,hy),(cx+5,hy+4),(cx+1,hy+1),(cx-2,hy+3)],fill=hair)
    else:draw.polygon([(cx-6,hy),(cx-4,hy-4),(cx+4,hy-3),(cx+7,hy),(cx+5,hy+3),(cx-5,hy+2)],fill=hair)
def make_sheet(spec):
    name,shirt,hair,skin,style,shorts,boot,no=spec;cols=[rgba(c) for c in (shirt,hair,skin,shorts,boot)];im=Image.new('RGBA',(W*F,H*len(ANIMS)),(0,0,0,0));d=ImageDraw.Draw(im)
    for row,act in enumerate(ANIMS):
        for fr in range(F):paint(d,fr*W,row*H,fr,act,*cols[:3],style,cols[3],cols[4],no)
    return im

def pack(group,specs):
    cols=3;cw,ch=W*F,H*len(ANIMS);rows=(len(specs)+cols-1)//cols;atlas=Image.new('RGBA',(cols*cw,rows*ch),(0,0,0,0));frames={};keys=[]
    for i,(key,spec) in enumerate(specs):
        im=make_sheet(spec);gx=(i%cols)*cw;gy=(i//cols)*ch;atlas.alpha_composite(im,(gx,gy));keys.append((key,i))
        for row,act in enumerate(ANIMS):
            for fr in range(F):frames[f'{i:x}_{row:x}_{fr:x}']={'frame':{'x':gx+fr*W,'y':gy+row*H,'w':W,'h':H}}
    # RGB quantization retains transparency and cuts mobile bandwidth.
    atlas.quantize(colors=96,method=Image.Quantize.FASTOCTREE).save(OUT/(group+'.png'),optimize=True)
    meta={'app':'BLUE LOCK U20','version':'1.0','image':group+'.png','format':'RGBA8888','size':{'w':cols*cw,'h':rows*ch},'scale':'1'}
    (OUT/(group+'.json')).write_text(json.dumps({'frames':frames,'meta':meta},separators=(',',':')));return keys
# Generate named character atlases (max 6 unique characters per texture).
atlas_index={};groups=[]
for i in range(0,len(CAST),6):
    group=f'cast-{i//6+1}';batch=CAST[i:i+6];keys=pack(group,[(c[0].lower().replace(' ','-'),c) for c in batch]);groups.append(group);atlas_index.update({k[0]:{'group':group,'id':k[1]} for k in keys})
# Generate 11 distinct original players for each national team.
for country,(shirt,shorts,skin) in COUNTRIES.items():
    group='npc-'+country.lower();members=[]
    for idx in range(1,12):
        key=f'{group}-{idx}';style=STYLES[(idx+len(country))%len(STYLES)];hair=HAIRS[(idx*3+len(country))%len(HAIRS)];members.append((key,(key,shirt,hair,skin,style,shorts,0x171A20,idx)))
    keys=pack(group,members);groups.append(group);atlas_index.update({k[0]:{'group':group,'id':k[1]} for k in keys})
# Pixel ball, four rotation states.
ball=Image.new('RGBA',(64,16),(0,0,0,0))
for fr in range(4):
    d=ImageDraw.Draw(ball);ox=fr*16;d.ellipse((ox+1,1,ox+14,14),fill=(240,241,228,255),outline=(22,28,34,255),width=1);d.polygon([(ox+6+fr%2,4),(ox+9,4+fr%3),(ox+8,8),(ox+5,7)],fill=(32,41,51,255))
ball.save(OUT/'ball.png',optimize=True)
manifest={'frameWidth':W,'frameHeight':H,'framesPerAnimation':F,'animations':ANIMS,'characters':[c[0] for c in CAST],'countryPlayers':{c:[f'npc-{c.lower()}-{i}' for i in range(1,12)] for c in COUNTRIES},'atlasIndex':atlas_index,'atlasGroups':groups,'totalFrames':len(atlas_index)*len(ANIMS)*F,'atlasFramesPerSheet':len(ANIMS)*F}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2));print(f'{len(atlas_index)} unique players; {len(groups)} atlases; {manifest["totalFrames"]} frames; {sum(p.stat().st_size for p in OUT.glob("*.png"))//1024} KB PNG total')
