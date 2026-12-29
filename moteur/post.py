"""s t1 t2… : planche st.jpg des images s_<t>.jpg ; sinon : post.py sortie.mp4 nb_images (flux JPEG sur stdin)"""
import cv2,numpy as np,sys,struct,subprocess,os
W,H=1080,1920
post=lambda f:f if f.shape[0]==H else cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
if __name__=='__main__':
    if sys.argv[1]=='s':
        ims=[cv2.resize(post(cv2.imread(f's_{t}.jpg')),(432,768),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]
        n=6;ims+= [ims[0]*0]*((-len(ims))%n);cv2.imwrite('st.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]),[1,90])
    else:
        o=sys.argv[1];p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','tmp_'+o],stdin=subprocess.PIPE);n=0
        while True:
            h=sys.stdin.buffer.read(4)
            if len(h)<4:break
            d=sys.stdin.buffer.read(struct.unpack('<I',h)[0]);p.stdin.write(post(cv2.imdecode(np.frombuffer(d,np.uint8),1)).tobytes());n+=1
        p.stdin.close();assert p.wait()==0;print(o,n)
        if n==int(sys.argv[2]):os.rename('tmp_'+o,o)
