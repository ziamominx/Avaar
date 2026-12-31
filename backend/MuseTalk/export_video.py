"""Single-pass video and audio export for MuseTalk."""
import subprocess

def encode(source_args, audio, output, mode):
    crf, preset = {'preview': ('21','veryfast'), 'balanced': ('17','medium'),
                   'ultra': ('14','slow')}[mode]
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error',*source_args,
                    '-i',audio,'-map','0:v:0','-map','1:a:0','-c:v','libx264',
                    '-threads','4','-pix_fmt','yuv420p','-preset',preset,'-crf',crf,
                    '-c:a','aac','-b:a','160k','-movflags','+faststart',output], check=True)
