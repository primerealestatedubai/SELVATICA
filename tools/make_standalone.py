import re,shutil,os
S='/tmp/claude-0/-home-user-SELVATICA/d3157843-5b80-516a-96cc-76e0e7d0ee80/scratchpad/site2'
R='/home/user/SELVATICA/site'
a=open(S+'/artifact.html').read()
i=a.index('<style>'); body=a[i:]
head='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Prime PropTech AI</title>
<meta name="description" content="Hover each level of the tower, open the rooftop amenities, the terrace, or walk through a furnished apartment by scrolling.">
<meta name="theme-color" content="#0b1a28">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600&family=Inter:wght@500;600&family=Cormorant+Garamond:wght@400;500;600&family=Jost:wght@400;500&display=swap">
'''
j=body.index('</style>')+len('</style>')
out=head+body[:j]+'\n</head>\n<body>'+body[j:]+'\n</body>\n</html>\n'
open(R+'/index.html','w').write(out)
for f in ['building.webp','logo_prime_white.png','logo_prime_black.png','logo_selvatica.png','plan_main.webp','plan_top.webp','units.json','residence.webp','res30.webp','res20.webp','plan20n.webp','plan20.webp','plan30.webp','area_pool.webp','area_terrace.webp','modal_bld.webp','tb30_living.webp','tb30_dining.webp','tb30_kitchen.webp','tb30_master.webp','tb20_living.webp','tb20_dining.webp','tb20_kitchen.webp','tb20n_living.webp','tb20n_dining.webp','tb20n_kitchen.webp','tb20_master.webp','tb20_bed2.webp','tb30_closet.webp','tb30_wash.webp','tb20_closet.webp','tb20_wash.webp','stage1.mp4','stage2.mp4','stage3.mp4','stage7.mp4','stage14.mp4','stage12.mp4','walk1.mp4','walk2.mp4','walk3.mp4','walk1r.mp4','walk2r.mp4','walk3r.mp4','stage20_k15.mp4','stage30_v2.mp4','stage30_v3.mp4','pool_flight.mp4','social.mp4','social_r.mp4','walk20_1.mp4','walk20_1r.mp4','walk20_2.mp4','walk20_2r.mp4','walk20_3.mp4','walk20_3r.mp4','walk20_4.mp4','walk20_4r.mp4','tb20_island.webp','plan_living20.mp4','living_plan20.mp4','walk20b_1.mp4','walk20b_1r.mp4','walk20b_2.mp4','walk20b_2r.mp4','walk20b_3.mp4','walk20b_3r.mp4']:
    shutil.copy(S+'/'+f,R+'/'+f)
print('written',len(out))
