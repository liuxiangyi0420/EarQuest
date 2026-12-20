import ctypes as c, wave, subprocess, pathlib
p=pathlib.Path(__file__).parent
f=c.CDLL('libfluidsynth.so.3')
def bind(n,rest,args):
 x=getattr(f,n);x.restype=rest;x.argtypes=args;return x
P=c.c_void_p; I=c.c_int
s=bind('new_fluid_settings',P,[])(); bind('fluid_settings_setnum',I,[P,c.c_char_p,c.c_double])(s,b'synth.sample-rate',44100)
y=bind('new_fluid_synth',P,[P])(s); sf=bind('fluid_synth_sfload',I,[P,c.c_char_p,I])(y,str(p/'TimGM6mb.sf2').encode(),1)
select=bind('fluid_synth_program_select',I,[P,I,I,I,I]); on=bind('fluid_synth_noteon',I,[P,I,I,I]); off=bind('fluid_synth_noteoff',I,[P,I,I]); write=bind('fluid_synth_write_s16',I,[P,I,P,I,I,P,I,I]); reset=bind('fluid_synth_all_sounds_off',I,[P,I])
for name,program in [('piano',0),('guitar',24)]:
 select(y,0,sf,0,program)
 for note in range(48,85,3):
  reset(y,0);on(y,0,note,85);buf=(c.c_short*(44100*2))();write(y,33075,buf,0,2,buf,1,2);off(y,0,note);tail=(c.c_short*(22050*2))();write(y,22050,tail,0,2,tail,1,2)
  tmp=p/'temp.wav'
  with wave.open(str(tmp),'wb') as w:w.setparams((2,2,44100,0,'NONE','not compressed'));w.writeframes(bytes(buf)[:33075*4]+bytes(tail))
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(tmp),'-ac','1','-b:a','96k',str(p/f'{name}-{note}.mp3')],check=True)
  tmp.unlink()
