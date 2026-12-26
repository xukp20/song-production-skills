#!/usr/bin/env python3
"""Validate and export prepared lyric display cues. Never acquire source media."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import tempfile
import shutil

DEFAULT = Path(__file__).resolve().parents[1]/"assets"/"classic-4x3.json"

def get_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate(d):
    if not isinstance(d,dict) or type(d.get("version")) is not int or d["version"]!=1:
        raise ValueError("cue version must be 1")
    duration=d.get("duration_ms")
    if type(duration) is not int or duration<=0 or not isinstance(d.get("cues"),list):
        raise ValueError("positive integer duration_ms and cues array required")
    previous=0; seen=set()
    for cue in d["cues"]:
        if not isinstance(cue,dict): raise ValueError("cue object required")
        id=cue.get("id"); a=cue.get("start_ms"); b=cue.get("end_ms")
        if not isinstance(id,str) or not id.strip() or id in seen:
            raise ValueError("unique cue IDs required")
        if type(a) is not int or type(b) is not int or not previous<=a<b<=duration:
            raise ValueError(f"{id}: invalid, overlapping or unordered cue")
        cols=cue.get("columns")
        if not isinstance(cols,list) or not 1<=len(cols)<=2: raise ValueError(f"{id}: one/two columns required")
        active=False
        for c in cols:
            if not isinstance(c,dict) or not isinstance(c.get("lines"),list): raise ValueError(f"{id}: invalid column")
            if "role" in c and (not isinstance(c["role"],str) or "\n" in c["role"] or "\r" in c["role"]):
                raise ValueError(f"{id}: invalid role")
            for l in c["lines"]:
                if (not isinstance(l,dict) or not isinstance(l.get("language"),str) or
                    not re.fullmatch(r"[a-zA-Z]{1,8}(?:-[A-Za-z0-9]{1,8})*",l["language"]) or
                    not isinstance(l.get("text"),str) or not l["text"].strip() or "\r" in l["text"] or
                    any(not part.strip() for part in l["text"].split("\n"))):
                    raise ValueError(f"{id}: invalid language/text/empty physical line")
                active=True
        if not active: raise ValueError(f"{id}: all columns empty")
        seen.add(id);previous=b
    return d

def profile(p):
    if not isinstance(p,dict): raise ValueError("profile object required")
    for k in ("width","height","role_size","text_size","line_gap"):
        if type(p.get(k)) is not int or p[k] <= 0: raise ValueError(f"invalid profile {k}")
    if p["width"]%2 or p["height"]%2 or max(p["width"],p["height"])>8192:
        raise ValueError("profile requires even dimensions <=8192")
    if not isinstance(p.get("font"),str) or not p["font"].strip() or any(x in p["font"] for x in ",\r\n{}"):
        raise ValueError("invalid font")
    margin=p.get("safe_margin",.08)
    if type(margin) not in (int,float) or not math.isfinite(margin) or not 0.02<=margin<=.25:
        raise ValueError("invalid safe margin")
    p=dict(p);p["safe_margin"]=margin
    return p

def stamp(ms, vtt=False):
    seconds,ms=divmod(ms,1000);minute,sec=divmod(seconds,60);h,m=divmod(minute,60)
    return f"{h:02}:{m:02}:{sec:02}{'.' if vtt else ','}{ms:03}"

def flat_text(cue):
    cols=[]
    for col in cue["columns"]:
        if not col["lines"]: continue
        lines=[x["text"] for x in col["lines"]]
        if col.get("role"): lines.insert(0,col["role"])
        cols.append("\n".join(lines))
    return "\n".join(cols)

def simple_subs(d,vtt=False):
    blocks=["WEBVTT"] if vtt else []
    for i,c in enumerate(d["cues"],1):
        body=flat_text(c)
        # VTT markup needs escaping; SRT readers vary, so preserve simple plain text.
        if vtt:
            body=body.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
        header=stamp(c["start_ms"],vtt)+" --> "+stamp(c["end_ms"],vtt)
        blocks.append(("" if vtt else str(i)+"\n")+header+"\n"+body)
    return "\n\n".join(blocks)+"\n"

def positioned(c,p):
    """(x,y,text,size,box_width), center anchors for each physical line."""
    w,h=p["width"],p["height"]
    cols=c["columns"]; m=p["safe_margin"]; inner=w*(1-2*m)
    gap=w*.045 if len(cols)==2 else 0
    box=(inner-gap*(len(cols)-1))/len(cols)
    for j,col in enumerate(cols):
        rows=[]
        if col["lines"] and col.get("role"): rows.append((col["role"],p["role_size"]))
        for line in col["lines"]:
            rows.extend((text,p["text_size"]) for text in line["text"].split("\n"))
        heights=[s*1.25 for _,s in rows]
        total=sum(heights)+max(0,len(rows)-1)*p["line_gap"]
        if total>h*(1-2*m): raise ValueError(f"{c['id']}: vertical overflow")
        x=w*m+(box+gap)*j+box/2
        y=(h-total)/2
        for (text,size),height in zip(rows,heights):
            yield x,y+height/2,text,size,box
            y+=height+p["line_gap"]

def ass_time(ms):
    # Use one nearest-centisecond rule on both adjacent boundaries.
    tick=(ms+5)//10; whole,cs=divmod(tick,100); minute,s=divmod(whole,60);h,m=divmod(minute,60)
    return f"{h}:{m:02}:{s:02}.{cs:02}"

def ass(d,p):
    out=[f"[Script Info]\nScriptType: v4.00+\nPlayResX: {p['width']}\nPlayResY: {p['height']}\nWrapStyle: 2\nScaledBorderAndShadow: yes",
         "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
         f"Style: Default,{p['font']},{p['text_size']},&H00FFFFFF,&H000000FF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,2,0,5,0,0,0,1",
         "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for c in d["cues"]:
        start,end=ass_time(c["start_ms"]),ass_time(c["end_ms"])
        if start==end: raise ValueError(f"{c['id']}: shorter than ASS time resolution")
        for x,y,t,s,_ in positioned(c,p):
            if any(k in t for k in "{}\\"): raise ValueError("ASS reference exporter does not support literal braces/backslashes; use another renderer")
            prefix="{\\an5\\pos("+str(round(x))+","+str(round(y))+")\\fs"+str(s)+"}"
            out.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{prefix}{t}")
    return "\n".join(out)+"\n"

def pptx(d,p,bg,path):
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    r=Presentation(); r.slide_width=Inches(10*p["width"]/p["height"]);r.slide_height=Inches(10)
    unit=r.slide_height/p["height"]
    def slide(c,a,b):
        sl=r.slides.add_slide(r.slide_layouts[6])
        fill=sl.background.fill;fill.solid();fill.fore_color.rgb=RGBColor(0,0,0)
        if bg: sl.shapes.add_picture(str(bg),0,0,width=r.slide_width,height=r.slide_height)
        if c:
            for x,y,t,s,box in positioned(c,p):
                height=s*1.25; tb=sl.shapes.add_textbox(int((x-box/2)*unit),int((y-height/2)*unit),int(box*unit),int(height*unit))
                tf=tb.text_frame;tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
                tf.word_wrap=False;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
                par=tf.paragraphs[0];par.alignment=PP_ALIGN.CENTER;run=par.add_run();run.text=t
                run.font.name=p["font"];run.font.size=Pt(s*720/p["height"]);run.font.color.rgb=RGBColor(255,255,255)
        sl.notes_slide.notes_text_frame.text=f"Cue {c['id'] if c else 'blank'}: {a}–{b} ms (duration {b-a} ms)"
    cursor=0
    for c in d["cues"]:
        if c["start_ms"]>cursor: slide(None,cursor,c["start_ms"])
        slide(c,c["start_ms"],c["end_ms"]);cursor=c["end_ms"]
    if cursor<d["duration_ms"]: slide(None,cursor,d["duration_ms"])
    r.save(str(path))

def audio_duration(audio):
    raw=subprocess.check_output(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=duration:format=duration","-of","json",str(audio)],text=True)
    data=json.loads(raw);streams=data.get("streams",[])
    if not streams: raise ValueError("supplied audio has no audio stream")
    for value in (streams[0].get("duration"),data.get("format",{}).get("duration")):
        try:
            d=float(value)
            if math.isfinite(d) and d>0:return d
        except (ValueError,TypeError):pass
    raise ValueError("could not determine audio duration")

def video(d,p,bg,audio,path):
    seconds=d["duration_ms"]/1000
    if audio and abs(audio_duration(audio)-seconds)>0.1:
        raise ValueError("audio duration does not match cue clock within 100ms")
    with tempfile.TemporaryDirectory() as temp:
        work=Path(temp);(work/"cues.ass").write_text(ass(d,p),encoding="utf-8")
        w,h=p["width"],p["height"]
        args=["ffmpeg","-nostdin","-hide_banner","-loglevel","error","-n"]
        if bg: args+=["-loop","1","-framerate","30","-i",str(bg)]
        else: args+=["-f","lavfi","-i",f"color=c=black:s={w}x{h}:r=30"]
        if audio: args+=["-i",str(audio)]
        args+=["-map","0:v:0","-vf",f"scale={w}:{h},setsar=1,ass=cues.ass","-t",str(seconds),
               "-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p"]
        if audio:args+=["-map","1:a:0","-c:a","aac","-b:a","320k"]
        else:args+=["-an"]
        args+=["-movflags","+faststart",str(path)]
        subprocess.run(args,cwd=work,check=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cues",type=Path);parser.add_argument("output",type=Path)
    parser.add_argument("--profile",type=Path,default=DEFAULT)
    parser.add_argument("--background",type=Path)
    parser.add_argument("--audio",type=Path)
    a=parser.parse_args()
    try:
        d=validate(get_json(a.cues));p=profile(get_json(a.profile))
        output=a.output.resolve();ext=output.suffix.lower()
        if ext not in {".srt",".vtt",".ass",".pptx",".mp4"}:raise ValueError("unsupported extension")
        if a.background and ext not in {".pptx",".mp4"}: raise ValueError("background requires PPTX/MP4")
        if a.audio and ext!=".mp4":raise ValueError("audio requires MP4")
        if output.exists():raise FileExistsError(output)
        bg=a.background.resolve(strict=True) if a.background else None
        audio=a.audio.resolve(strict=True) if a.audio else None
        output.parent.mkdir(parents=True,exist_ok=True)
        # Temporary file lives beside destination; no partial output on failure.
        with tempfile.TemporaryDirectory(dir=output.parent) as td:
            tmp=Path(td)/output.name
            if ext in {".srt",".vtt",".ass"}:
                tmp.write_text(ass(d,p) if ext==".ass" else simple_subs(d,ext==".vtt"),encoding="utf-8")
            elif ext==".pptx":pptx(d,p,bg,tmp)
            else:video(d,p,bg,audio,tmp)
            with output.open("xb") as dest,tmp.open("rb") as src:
                try:shutil.copyfileobj(src,dest)
                except BaseException:
                    dest.close();output.unlink(missing_ok=True);raise
        print(json.dumps({"output":str(output),"cues":len(d["cues"]),"duration_ms":d["duration_ms"]}))
    except (OSError,ValueError,ImportError,subprocess.CalledProcessError) as exc:parser.exit(1,f"Render failed: {exc}\n")
if __name__=="__main__":main()
