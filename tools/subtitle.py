"""Build local captioned cutscenes from the supplied video's own audio and frames."""
import subprocess as sp,sys,json,hashlib,re
from pathlib import Path
folder=Path('work/source/movie')
cli=Path('work/source/moflex-cli/moflex.exe')
def run(*cmd):sp.run([str(a) for a in cmd],check=True)
def audio(path):
    return sp.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).strip()
def info(path):
    stats=sp.check_output([str(cli),'info',str(path)]).decode()
    assert '400x240' in stats and '1001/24000' in stats and '48000 Hz, 2 ch' in stats,stats
    return list(map(int,re.findall(r'packets=(\d+)',stats)))
def cues(name):
    return Path('work/translation/en/subtitles')/(name+('.ass' if name.endswith('_OP') else '.draft.srt'))
def build(n,write):
    name='TOTW_RU_'+str(n)
    src=folder/(name+'.moflex')
    sub=cues(name)
    dst=folder/'subtitled'/src.name
    yuv=folder/(name+'.yuv')
    vid=folder/(name+'.silent.moflex')
    style='FontName=Lato,Fontsize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H00150904,Outline=1.5,Shadow=0,Bold=1,MarginV=10,MarginL=7,MarginR=7'
    count=info(src)
    print(name,count,sub.read_text(encoding='utf-8-sig').splitlines()[2],flush=True)
    if not write:return
    dst.parent.mkdir(exist_ok=True)
    if n=='OP':style=''
    run('ffmpeg','-nostdin','-v','error','-y','-i',src,'-map','0:v:0','-an','-vf',"subtitles="+sub.as_posix()+":fontsdir=tools/fonts/Lato"+(":force_style='"+style+"'" if style else ""),'-pix_fmt','yuv420p','-fps_mode','passthrough','-f','rawvideo',yuv)
    assert yuv.stat().st_size==400*240*3//2*count[0]
    run(cli,'encode',yuv,'-o',vid,'--like',src,'--no-audio','--threads',3,'--gop',24,'-q',24,'--pq',25)
    run(cli,'mix',vid,src,dst)
    assert info(dst)==count
    assert audio(src)==audio(dst)
    run(cli,'verify',dst)
    print(name,'audio packet hash OK',src.stat().st_size,dst.stat().st_size,flush=True)
if __name__=='__main__':
    for i in [int(v) for v in sys.argv[1:] if v.isdigit()] or (['OP'] if 'OP' in sys.argv else [1,2,3,4,'OP']):build(i,'--write' in sys.argv)
