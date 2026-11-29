import asyncio, json, subprocess, wave
import numpy as np
from scipy import signal
import edge_tts
from story import ROOT, BEATS, VOICES, CAST

OUT = ROOT/'voices'
SR = 24000
FPS = 24
limiter = asyncio.Semaphore(4)

def ff(command):
    return subprocess.run(['ffmpeg', '-v','error','-nostdin',*command],check=True,capture_output=True).stdout

async def utterance(index, beat):
    key, person, caption, pause = beat
    mp3 = OUT/f'{index:02}_{key}.mp3'
    word_file=mp3.with_suffix('.json')
    speech = caption.replace(' | ', ' ').replace('“','').replace('”','').replace('’',"'")
    rates = {'Pinky':'+5%','Brain':'+8%','Harry':'+6%','Kumar':'+4%', 'Menu':'+6%'}
    rate={'choices':'-3%', 'my_phone':'-4%', 'still':'-5%', 'transfer':'-1%', 'supervised':'-3%', 'tag':'-5%'}.get(key, rates[person])
    pitch={'choices':'+1Hz','transfer':'+2Hz','supervised':'+2Hz','tag':'-3Hz'}.get(key,'+0Hz')
    if not (mp3.exists() and mp3.stat().st_size>500 and word_file.exists()):
        async with limiter:
            for attempt in range(3):
                try:
                    client=edge_tts.Communicate(speech, VOICES[person], rate=rate, pitch=pitch, boundary='WordBoundary', connect_timeout=10,receive_timeout=20)
                    data=bytearray(); words=[]
                    async for chunk in client.stream():
                        if chunk['type']=='audio': data.extend(chunk['data'])
                        if chunk['type']=='WordBoundary': words.append([round(chunk['offset']/1e7,4), round(chunk['duration']/1e7,4), chunk['text']])
                    if len(data)<500: raise RuntimeError('no speech')
                    mp3.write_bytes(data);word_file.write_text(json.dumps(words));break
                except Exception as err:
                    if attempt==2: raise
                    await asyncio.sleep(.5+attempt)
    print('Voiced', key, flush=True)

async def main():
    await asyncio.gather(*(utterance(i,b) for i,b in enumerate(BEATS)))

if __name__ == '__main__':
    asyncio.run(main())
    rng=np.random.default_rng(7373)
    pos=round(2.45*SR); clips=[]; beats=[]
    for i,(key,person,caption,pause) in enumerate(BEATS):
        path=OUT/f'{i:02}_{key}.mp3'
        mono=np.frombuffer(ff(['-i',str(path),'-ac','1','-ar',str(SR),'-f','f32le','-']),dtype='<f4').copy()
        idx=np.flatnonzero(np.abs(mono)>.009)
        start=max(0,int(idx[0]) - int(SR*.035)); end=min(len(mono),int(idx[-1])+int(SR*.06))
        mono=mono[start:end]; mono[:150]*=np.linspace(0,1,150); mono[-150:]*=np.linspace(1,0,150)
        if person=='Menu':
            mono=signal.sosfilt(signal.butter(2,(365,3300),btype='bandpass',fs=SR,output='sos'),mono).astype('f')
        # Level the dialogue by voiced power without flattening the actor's inflection.
        power=signal.convolve(mono**2,np.ones(360)/360,mode='same',method='fft'); strong=power[power>max(power.max()*.008,.000012)]
        gain=np.clip(.115/(np.sqrt(strong.mean())+.0001), .60,1.80)
        mono*=gain
        if np.max(np.abs(mono))>.84: mono*=.84/np.max(np.abs(mono))
        at=pos/SR; stop=(pos+len(mono))/SR
        words=json.loads(path.with_suffix('.json').read_text())
        words=[[max(0,o-start/SR),d,w] for o,d,w in words]
        parts=caption.split(' | ')
        captions=[]; index=0; split_times=[at]
        for part in parts[:-1]:
            index+=len(part.split())
            split_times.append(at+words[index][0] if index<len(words) else at+(stop-at)*len(part)/len(caption))
        split_times.append(stop+.12)
        for j,part in enumerate(parts):captions.append([split_times[j],split_times[j+1],part])
        beats.append(dict(key=key, person=person, start=at, speech_end=stop,end=stop+pause, captions=captions))
        clips.append((pos,mono))
        pos+=len(mono)+round(pause*SR)
    total_frames=int(np.ceil((pos/SR+3.50)*FPS)); total=total_frames/FPS
    mix=np.zeros((round(total*SR),2),dtype=np.float32)
    def add(at,a,pan=0):
        i=round(at*SR); j=min(i+len(a),len(mix)); a=a[:j-i]
        mix[i:j,0]+=a*(1-pan*.48);mix[i:j,1]+=a*(1+pan*.48)
    pans={'Brain':-.10,'Pinky':.1,'Harry':-.06,'Kumar':.06, 'Menu':0}
    for (p,a),beat in zip(clips,beats):add(p/SR,a,pans[beat['person']])
    def tick(at,v=.1,pan=0,big=False):
        n=round(.115*SR);t=np.arange(n)/SR;noise=rng.normal(0,1,n)
        a=(np.sin(2*np.pi*(1000*t+430*t*t))*np.exp(-t*215)*.80 + np.sin(2*np.pi*2380*t)*np.exp(-t*285)*.52 + np.sin(2*np.pi*610*t)*np.exp(-t*68)*.22 + noise*np.exp(-t*260)*.26)
        if big: a+=np.sin(2*np.pi*94*t)*np.exp(-t*42)*.55
        add(at,v*a,pan);add(at+.065,v*.35*a,-pan)
    def pluck(at,midi,velocity,duration=.57,pan=0):
        t=np.arange(round(duration*SR))/SR;f=440*2**((midi-69)/12)
        a=(np.sin(2*np.pi*f*t)+.33*np.sin(4*np.pi*f*t+.15)+.12*np.sin(6*np.pi*f*t+.38))*np.exp(-t*6.3)
        a*=np.minimum(t/.006,1);a[-360:]*=np.linspace(1,0,360)
        add(at,velocity*a,pan)
    bykey={b['key']: b for b in beats}
    for at,note,vol,pan in [(.09,51,.104,-.24),(.27,63,.074,.17),(.49,67,.071,.24),(.69,70,.072,.16),(.93,68,.064,-.17),(1.19,63,.077,.12),(1.51,56,.083,-.24),(1.56,68,.047,.18)]:
        pluck(at,note,vol,.66,pan)
    events={}
    def tone(at,digit):
        t=np.arange(round(.126*SR))/SR;high=(1209,1336,1477)[digit-1]
        a=.065*(np.sin(t*2*np.pi*697)+np.sin(t*2*np.pi*high));a*=np.minimum(1,t/.01)*np.minimum(1,(.126-t)/.016)
        add(at,a,.08)
    def ring(at,brain=False):
        duration=.48;t=np.arange(round(duration*SR))/SR
        a=np.zeros_like(t)
        for start in (0,.24):
            p=t-start;gate=(p>=0)&(p<.173);b=p[gate]
            f=494 if brain else 440;c=554 if brain else 480
            a[gate]=.047*(np.sin(2*np.pi*f*b)+np.sin(2*np.pi*c*b))*np.minimum(1,b/.012)*np.minimum(1,(.173-b)/.019)
        add(at,a,-.26 if brain else .30)
    events['dial']=bykey['call']['speech_end']+.12;pluck(events['dial'],75,.050,.26,.13)
    for i,key in enumerate(('one','two','three')):
        at=bykey[key]['speech_end']+.11;events[key]=at;tone(at,i+1)
        events['ring_'+key]=at+.18;ring(at+.18,key=='three')
    at=bykey['transfer']['speech_end']+.13;events['transfer']=at;tick(at,.103,.11)
    events['ring_transfer']=at+.17;ring(at+.17)
    tail=beats[-1]['end'];events['end_ring']=tail+1.16;ring(events['end_ring'])
    for i,(off,note,vol) in enumerate([(.07,51,.101),(.28,63,.078),(.46,67,.071),(.65,70,.075),(.88,68,.061),(1.13,63,.074),(1.55,56,.1),(1.57,63,.071),(1.61,68,.048)]):
        pluck(tail+off,note,vol,.69,.16 if i%2 else -.23)
    mix=np.clip(mix,-.97,.97)
    with wave.open(str(ROOT/'mix.wav'),'wb') as wf:
        wf.setnchannels(2);wf.setsampwidth(2);wf.setframerate(SR);wf.writeframes((mix*32767).astype('<i2').tobytes())
    # Derive the speaker movement from the recorded voice, not the soundtrack.
    env=np.zeros(total_frames)
    for (start,mono) in clips:
        first=int(start/SR*FPS);last=min(len(env),int(np.ceil((start+len(mono))/SR*FPS)))
        for frame in range(first,last):
            lo=max(0,round(frame*SR/FPS)-start);hi=min(len(mono),lo+round(SR/FPS))
            if hi>lo:env[frame]=min(1,float(np.sqrt(np.mean(mono[lo:hi]**2)))/.18)
    np.save(ROOT/'energy.npy',env)
    (ROOT/'timing.json').write_text(json.dumps({'beats':beats,'events':events,'total':total,'frames':total_frames,'fps':FPS},indent=1))
    print('Mixed',round(total,2),'seconds',len(beats),'lines',flush=True)
