# Level 20 flight in 1080p: close-up (L20_1) + through the glass (L20_2, first frame dropped) + lift to the plan (L20_3, first frame dropped), all Topaz 1080p upscales,
# then two of every three frames kept (frames n with n % 3 != 1), the same pattern as the 720p stage20_k15.mp4, so the speed table F20_R still fits (273 frames).
import subprocess,sys
W='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad'; F=W+'/f20'; crf=sys.argv[1] if len(sys.argv)>1 else '24'
fc="[0:v]setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=1,setpts=PTS-STARTPTS[b];[2:v]trim=start_frame=1,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0,select='not(eq(mod(n,3),1))',setpts=N/24/TB,fps=24[v]"
subprocess.run(['ffmpeg','-y','-v','error','-i',F+'/L20_1_up.mp4','-i',F+'/L20_2_up.mp4','-i',F+'/L20_3_up.mp4','-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-preset','slow','-crf',crf,'-g','6','-keyint_min','6','-sc_threshold','0','-pix_fmt','yuv420p','-movflags','+faststart',W+'/site2/stage20_k15.mp4'],check=True)
