from pathlib import Path
import shutil,sys
root=Path(__file__).resolve().parent
src=root/'hssp-vss'
paths={'codex':'.agents','claude':'.claude','gemini':'.gemini','antigravity':'.agent'}
if len(sys.argv)<2: sys.exit('python install.py PROJECT [codex claude gemini antigravity]')
base=Path(sys.argv[1]).resolve()
if not base.is_dir():sys.exit('Chọn thư mục dự án đang tồn tại')
for app in sys.argv[2:] or paths:
 dest=base/paths[app]/'skills'/'hssp-vss'
 if dest.exists():
  if not (dest/'.vss-installed').is_file():sys.exit('Đã có skill riêng tại '+str(dest))
  import datetime
  dest.rename(base/('.backup-hssp-'+app+'-'+datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')))
 shutil.copytree(src,dest,ignore=shutil.ignore_patterns('__pycache__'))
 (dest/'.vss-installed').touch()
 print(dest)
