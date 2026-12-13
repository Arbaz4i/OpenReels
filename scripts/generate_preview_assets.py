"""Generate neutral local preview graphics when original media binaries are unavailable."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "dashboard" / "public"
SCREENS = PUBLIC / "screens"
SCREENS.mkdir(parents=True, exist_ok=True)
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(size, bold=False):
    path = FONT_BOLD if bold else FONT_REG
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

BG = "#111116"
PANEL = "#1b1b23"
PANEL2 = "#24242e"
INK = "#f0ece5"
MUTED = "#96929d"
BRASS = "#d9a35d"
RULE = "#383741"


def rr(draw, box, radius=12, fill=PANEL, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, value, size=18, color=INK, bold=False):
    draw.text(xy, value, font=font(size, bold), fill=color)


def base_screen(w=1200, h=675, title="clip generator"):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    # product shell
    d.rectangle((0, 0, 170, h), fill="#17171e")
    d.line((170, 0, 170, h), fill=RULE, width=1)
    rr(d, (24, 22, 56, 54), 9, BRASS)
    d.polygon([(36, 30), (36, 46), (49, 38)], fill="#1b1a19")
    text(d, (68, 26), "openshorts", 17, INK, True)
    for i, label in enumerate(["clips", "ai shorts", "studio", "history", "settings"]):
        y = 95 + i * 48
        if i == 0:
            rr(d, (15, y - 8, 154, y + 28), 8, PANEL2)
            d.rectangle((15, y - 2, 18, y + 22), fill=BRASS)
        text(d, (38, y), label, 13, INK if i == 0 else MUTED)
    d.line((170, 64, w, 64), fill=RULE, width=1)
    text(d, (204, 23), title, 16, INK, True)
    rr(d, (w - 160, 17, w - 28, 48), 14, PANEL2, RULE)
    text(d, (w - 143, 27), "workspace", 12, MUTED)
    return im, d


def draw_people_scene(w, h, people=1):
    im = Image.new("RGB", (w, h), "#49453f")
    d = ImageDraw.Draw(im)
    d.rectangle((0, int(h*.52), w, h), fill="#2b3031")
    d.ellipse((int(w*.68), int(h*.10), int(w*.90), int(h*.31)), fill="#c39a68")
    d.polygon([(0,int(h*.62)),(int(w*.2),int(h*.40)),(int(w*.42),int(h*.57)),(int(w*.61),int(h*.37)),(w,int(h*.61)),(w,h),(0,h)], fill="#363b3c")
    for i in range(people):
        cx = int(w*(0.32 if people == 2 and i == 0 else 0.68 if people == 2 else 0.5))
        head_y = int(h*(0.22 if people == 2 else 0.18))
        rw = int(w*(0.15 if people == 2 else 0.24))
        d.ellipse((cx-rw//2,head_y,cx+rw//2,head_y+int(h*.20)), fill="#b67f5e", outline="#292629", width=max(2,w//150))
        d.rounded_rectangle((cx-rw, head_y+int(h*.16), cx+rw, h+int(h*.1)), radius=rw//2, fill="#32373b" if i==0 else "#524b53", outline="#26282b", width=max(2,w//150))
    return im


def save_webp(im, path, quality=86):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, "WEBP", quality=quality, method=6)

# Wide application mockups used by feature/SEO sections.
for filename, title in [
    ("app-clipcard.webp", "clip generator"),
    ("app-editor.webp", "clip editor"),
    ("app-hook.webp", "hook editor"),
    ("app-subtitles.webp", "caption styles"),
    ("app-ugc.webp", "ai shorts gallery"),
    ("autopilot-channel-videos.webp", "channel videos"),
    ("autopilot-settings.webp", "autopilot settings"),
    ("connect-an-agent.webp", "connect an agent"),
    ("qwen4-gemini-summary.webp", "model comparison"),
    ("qwen4-gemini-review-row.webp", "review clips"),
]:
    w, h = (1500, 780) if filename in ["app-editor.webp", "app-clipcard.webp", "qwen4-gemini-review-row.webp"] else (1200, 675)
    im, d = base_screen(w, h, title)
    # headline + status
    text(d, (205, 92), title, 29, INK, True)
    text(d, (205, 134), "review the best moments from your source video", 14, MUTED)
    if "clipcard" in filename:
        for i in range(3):
            x = 205 + i * 405
            rr(d, (x, 190, x+370, 585), 14, PANEL, RULE)
            scene = draw_people_scene(338, 194, people=1 if i != 1 else 2)
            im.paste(scene, (x+16, 205))
            text(d, (x+16, 415), f"moment 0{i+1} · 00:{24+i*13}", 12, BRASS, True)
            text(d, (x+16, 446), ["the story behind the idea", "why the details matter", "a moment worth sharing"][i], 16, INK, True)
            rr(d, (x+16, 500, x+108, 532), 15, "#34302b")
            text(d, (x+34, 510), f"{88-i*5} / 100", 11, BRASS, True)
            text(d, (x+16, 551), "edit  ·  reframe  ·  export", 11, MUTED)
    elif "editor" in filename:
        # two monitor panes
        rr(d, (205, 185, 830, 520), 13, PANEL, RULE)
        rr(d, (848, 185, 1460, 520), 13, PANEL, RULE)
        src = draw_people_scene(590, 280, 2)
        out = draw_people_scene(250, 280, 1)
        im.paste(src, (225, 205))
        im.paste(out, (1028, 205))
        rr(d, (890, 235, 1385, 298), 8, "#17171d", "#4d483f")
        text(d, (920, 251), "this is the part worth keeping", 20, INK, True)
        rr(d, (205, 550, 1460, 640), 10, PANEL, RULE)
        for i in range(22):
            x = 228 + i*54
            d.rounded_rectangle((x, 575, x+38, 610), radius=5, fill=BRASS if i in range(5,11) else "#45414a")
    elif "hook" in filename:
        rr(d, (205, 190, 705, 610), 12, PANEL, RULE)
        rr(d, (228, 212, 445, 586), 14, "#3b3735")
        scene=draw_people_scene(185,340,1); im.paste(scene,(244,229))
        rr(d,(263,445,430,500),7,"#111116",BRASS)
        text(d,(277,456),"wait for this",17,INK,True)
        rr(d,(730,190,1460,610),12,PANEL,RULE)
        text(d,(765,220),"hook text",16,INK,True)
        rr(d,(765,258,1415,315),8,"#111116",RULE)
        text(d,(787,276),"wait for this",17,INK)
        for i,label in enumerate(["classic","pill","outline","dark"]):
            x=765+i*155; rr(d,(x,350,x+138,405),9,PANEL2,BRASS if i==1 else RULE); text(d,(x+18,370),label,13,INK)
        text(d,(765,460),"position",12,MUTED); text(d,(765,495),"top center",16,INK)
    elif "subtitle" in filename:
        for i in range(5):
            x=205+i*245
            rr(d,(x,190,x+220,600),12,PANEL,RULE)
            scene=draw_people_scene(188,330,1); im.paste(scene,(x+16,206))
            rr(d,(x+32,440,x+204,500),8,"#17171d",BRASS if i==1 else RULE)
            text(d,(x+47,458),["word by word","bold caption","lime highlight","soft pill","clean classic"][i],12,INK,True)
            text(d,(x+16,550),["default","hormozi","lime","pill","classic"][i],12,MUTED)
    elif "ugc" in filename:
        for i in range(4):
            x=205+i*300
            rr(d,(x,190,x+270,600),12,PANEL,RULE)
            scene=draw_people_scene(238,300,1); im.paste(scene,(x+16,206))
            text(d,(x+16,530),["product story","creator review","launch teaser","how it works"][i],14,INK,True)
            text(d,(x+16,562),"ai actor · voiceover · captions",10,MUTED)
    elif "autopilot" in filename:
        for i in range(4):
            y=190+i*95
            rr(d,(205,y,1460,y+74),9,PANEL,RULE)
            rr(d,(222,y+12,290,y+60),6,PANEL2)
            text(d,(315,y+14),["new channel upload","weekly product update","podcast highlights","studio session"][i],14,INK,True)
            text(d,(315,y+40),"clips ready · review before publishing",11,MUTED)
            rr(d,(1270,y+20,1425,y+52),14,"#2b302d")
            text(d,(1290,y+28),"scheduled",11,"#a8c8a7")
    elif "agent" in filename:
        for i, label in enumerate(["agent", "mcp endpoint", "clip pipeline"]):
            x=220+i*405
            rr(d,(x,245,x+340,470),14,PANEL,RULE)
            text(d,(x+25,275),label,17,INK,True)
            text(d,(x+25,320),["send a video URL", "process_video", "review the finished clips"][i],12,MUTED)
            rr(d,(x+25,385,x+315,430),7,"#111116",BRASS if i==1 else RULE)
            text(d,(x+42,399),["input · public link", "output · clip list", "status · completed"][i],11,BRASS)
        for x in (560,965):
            d.line((x,355,x+60,355),fill=BRASS,width=2)
    elif "qwen4-gemini-summary" in filename:
        for i, label in enumerate(["gemini", "local model"]):
            x=205+i*620
            rr(d,(x,190,x+570,610),12,PANEL,RULE)
            text(d,(x+26,220),label,18,INK,True)
            for j in range(5):
                rr(d,(x+26,275+j*57,x+540,317+j*57),6,PANEL2,RULE)
                text(d,(x+43,289+j*57),f"clip candidate {j+1}",12,INK)
                text(d,(x+430,290+j*57),f"{91-j*4}%",11,BRASS)
    else:
        for i in range(5):
            x=205+i*245
            rr(d,(x,195,x+220,610),10,PANEL,RULE)
            text(d,(x+15,220),f"clip {i+1}",14,INK,True)
            rr(d,(x+15,265,x+205,450),6,PANEL2)
            text(d,(x+15,490),"ready to review",12,MUTED)
    save_webp(im, SCREENS/filename)

# Before/after scenes and source imagery.
for filename, people, vertical in [
    ("case-split.webp",2,False), ("case-talk.webp",1,False),
    ("split-vertical.webp",2,True), ("talk-vertical.webp",1,True),
]:
    if vertical:
        im=draw_people_scene(480,850,people)
        d=ImageDraw.Draw(im)
        rr(d,(22,22,458,108),12,"#111116",BRASS)
        text(d,(42,38),"smart vertical frame",14,INK,True)
        text(d,(42,66),"captions stay clear",11,BRASS)
    else:
        im=draw_people_scene(1280,720,people)
        d=ImageDraw.Draw(im)
        rr(d,(28,26,480,112),12,"#111116",RULE)
        text(d,(50,43),"source scene",15,INK,True)
        text(d,(50,72),"speaker-aware reframing",12,BRASS)
    save_webp(im, SCREENS/filename)

# Podcast source still.
src=draw_people_scene(1280,720,2); d=ImageDraw.Draw(src)
rr(d,(35,30,500,112),12,"#111116",RULE); text(d,(58,48),"the original conversation",17,INK,True); text(d,(58,79),"16:9 SOURCE VIDEO",10,BRASS)
save_webp(src, SCREENS/"ep-source.webp")

# Six vertical moment previews.
for i in range(1,7):
    im=draw_people_scene(450,800,1 if i%2 else 2)
    d=ImageDraw.Draw(im)
    rr(d,(18,18,432,105),12,"#111116",BRASS)
    text(d,(35,34),f"moment 0{i}",16,INK,True)
    text(d,(35,68),f"SCORE  {88-i*3} / 100",10,BRASS)
    rr(d,(34,640,416,738),10,"#15151a",RULE)
    text(d,(52,660),"the detail worth keeping",14,INK,True)
    text(d,(52,690),"word-level captions",10,BRASS)
    save_webp(im, SCREENS/f"ep-clip-{i}.webp")

# Caption preview cards.
for i, name in enumerate(["default","hormozi","lime","oneword","pill"]):
    im=draw_people_scene(520,920,1); d=ImageDraw.Draw(im)
    bg = ["#17171d","#f1eee7","#8acb45","#17171d","#e9e3d8"][i]
    fg = [INK,"#111116","#142011",BRASS,"#151515"][i]
    rr(d,(28,650,492,770),12,bg,BRASS if i==2 else RULE)
    text(d,(52,670),"this is the",22,fg,True)
    text(d,(52,710),"moment to keep",22,fg,True)
    save_webp(im, SCREENS/f"caption-{name}.webp")

# Additional comparison assets.
for filename, vertical in [("qwen4-gemini-clip-gemini.webp",True),("qwen4-gemini-clip-qwen4.webp",True)]:
    im=draw_people_scene(540,960,1); d=ImageDraw.Draw(im)
    rr(d,(24,24,516,126),12,"#111116",BRASS); text(d,(48,44),filename.split('-')[-1].split('.')[0],17,INK,True); text(d,(48,82),"local analysis preview",11,BRASS)
    save_webp(im,SCREENS/filename)

# Brand mark.
logo=Image.new("RGBA",(256,256),"#17171e"); d=ImageDraw.Draw(logo)
d.rounded_rectangle((8,8,248,248),radius=56,fill="#202027",outline="#45414b",width=4)
d.rounded_rectangle((55,55,201,201),radius=38,outline=BRASS,width=12)
d.polygon([(111,92),(111,166),(172,129)],fill=BRASS)
logo.save(PUBLIC/"logo-openshorts.png")

# OpenGraph card and workflow preview.
og=Image.new("RGB",(1200,630),BG); d=ImageDraw.Draw(og)
rr(d,(58,60,110,112),14,BRASS); d.polygon([(77,72),(77,100),(99,86)],fill="#1b1a19")
text(d,(130,72),"openshorts",26,INK,True)
text(d,(66,190),"one long video.",64,INK,True); text(d,(66,270),"many good moments.",64,BRASS,True)
text(d,(70,380),"open-source AI video clipping studio",22,MUTED)
for i in range(3):
    x=780+i*115; rr(d,(x,130,x+90,510),14,PANEL,RULE)
    scene=draw_people_scene(74,300,1); og.paste(scene,(x+8,145))
    text(d,(x+13,470),f"0{i+1}",12,BRASS,True)
og.save(PUBLIC/"og-image.png")

flow=Image.new("RGB",(1200,820),BG); d=ImageDraw.Draw(flow)
text(d,(48,35),"openshorts · n8n content workflow",27,INK,True)
labels=[("new video", "watch channel"),("process", "find short moments"),("review", "approve clips"),("publish", "schedule socials")]
for i,(a,b) in enumerate(labels):
    x=60+i*285
    rr(d,(x,255,x+235,520),16,PANEL,BRASS if i==1 else RULE)
    rr(d,(x+28,290,x+72,334),10,PANEL2,BRASS)
    text(d,(x+28,365),a,20,INK,True); text(d,(x+28,410),b,13,MUTED)
    if i<3:
        d.line((x+238,385,x+277,385),fill=BRASS,width=3)
        d.polygon([(x+273,377),(x+288,385),(x+273,393)],fill=BRASS)
flow.save(PUBLIC/"n8n-content-machine-workflow.png")

# An animated before/after preview used by the README.
from PIL import ImageSequence
f1=draw_people_scene(960,540,2); f2=draw_people_scene(420,746,2).resize((960,540))
frames=[]
for base,label in [(f1,"SOURCE · WIDE"),(f2,"OUTPUT · VERTICAL")]:
 canvas=base.copy(); dd=ImageDraw.Draw(canvas); rr(dd,(25,25,380,92),11,"#111116",BRASS); text(dd,(45,45),label,17,INK,True); frames.append(canvas.convert("P",palette=Image.Palette.ADAPTIVE))
frames[0].save(ROOT/"screenshots"/"split-before-after.gif",save_all=True,append_images=frames[1:],duration=1000,loop=0)

# Also make the PNG variant used by an older SEO feature-card reference.
Image.open(SCREENS/"qwen4-gemini-summary.webp").save(SCREENS/"qwen4-gemini-summary.png")
print("Generated local preview assets in", PUBLIC)
