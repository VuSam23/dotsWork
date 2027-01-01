"""Draw the study card landscape and the smaller decorative pine trees."""
import random,math
from pathlib import Path
random.seed(233)
r=random.uniform
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="420" viewBox="0 0 900 420" preserveAspectRatio="none">
<defs>
<linearGradient id="sky" x2="0" y2="100%"><stop stop-color="#dbf2ed"/><stop offset=".57" stop-color="#f1faf2"/><stop offset="1" stop-color="#c9e6dd"/></linearGradient>
<radialGradient id="light"><stop stop-color="#fffef2" stop-opacity=".68"/><stop offset="1" stop-color="#ffffef" stop-opacity="0"/></radialGradient>
<linearGradient id="sun" x2="0" y2="100%"><stop stop-color="#ff976f"/><stop offset="1" stop-color="#ffbf90"/></linearGradient>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".57" numOctaves="3" stitchTiles="stitch"/></filter>
<g id="bird" fill="#346966"><path d="M0 0Q5 -3 10 3Q13 -5 24 -5Q16 -4 11 6Q6 1 0 0"/></g>
<g id="pine" fill="currentColor"><path d="M-1 0L0 -53L1 0Z"/>''']
for j in range(15):
 y=-52+3*j;w=2+.7*j
 for side in [-1,1]:
  x=side*w*r(.65,1.25)
  svg.append(f'<path d="M0 {y} l{x:.1f} 6 -{0 if side==-1 else 2} -1 L{x*1.2:.1f} {y+7} L0 {y+4}Z"/>')
svg+=['''</g></defs><path fill="url(#sky)" d="M0 0H900V420H0z"/><ellipse fill="url(#light)" cx="400" cy="213" rx="454" ry="240"/>
<circle cx="730" cy="129" r="37" fill="url(#sun)"/>
<g fill="#fafff4" opacity=".75"><path d="M601 141q95 -3 116 -3q34 0 93 4zM678 152q78 -8 184 -3zM-30 143q111 -5 231 0zM44 154q120 -6 222 -1z"/></g>
<use href="#bird" transform="translate(189 128) rotate(9) scale(.85)"/><use href="#bird" transform="translate(217 112) rotate(-9) scale(.6)"/><use href="#bird" transform="translate(226 138) rotate(-1) scale(.44)"/>''']
def pts(a,b,scale):
 x,y=a;u,v=b
 if u-x<3:return [a]
 mid=(.5*(x+u),.5*(y+v)+r(-1,1)*scale)
 return pts(a,mid,scale*.63)+pts(mid,b,scale*.63)
def mountain(id,points,col,fog,trees=0):
 ps=sum([pts(a,b,min(12,(b[0]-a[0])*.16)) for a,b in zip(points,points[1:])],[])+points[-1:]
 s=' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)
 svg.append(f'<defs><linearGradient id="m{id}" x2="0" y2="100%"><stop stop-color="{col}"/><stop offset="1" stop-color="{fog}"/></linearGradient></defs><path fill="url(#m{id})" d="M{s} V431H0Z"/>')
 if trees:
  for x,y in ps:
   if y>399 or random.random()>.42:continue
   scale=trees*r(.2,1.12)
   svg.append(f'<use href="#pine" color="{col}" transform="translate({x:.1f} {y+4:.1f}) scale({scale:.2f})"/>')
mountain(0,[(0,138),(40,164),(82,214),(158,239),(193,211),(233,248),(280,264),(366,344),(506,338),(560,279),(627,255),(665,222),(685,235),(756,192),(817,148),(850,153),(900,122)],'#bfdfd6','#f5faf0')
mountain(1,[(0,201),(57,180),(125,247),(164,259),(201,283),(241,265),(341,326),(400,365),(550,325),(599,297),(655,282),(745,214),(781,228),(850,181),(900,175)],'#a4cec3','#ebf6eb')
mountain(2,[(0,208),(58,254),(123,280),(155,270),(214,315),(278,313),(358,359),(450,373),(570,352),(671,292),(764,267),(811,240),(838,228),(900,193)],'#82bcae','#eaf6e9')
svg.append('<path fill="#daeee6" d="M0 351H900V420H0z"/>')
for j in range(65):
 x=r(0,900);y=r(352,420)
 svg.append(f'<path d="M{x:.1f} {y:.1f}h{r(5,100):.0f}" stroke="#f6ffed" opacity=".81"/>')
mountain(3,[(0,255),(51,260),(96,291),(158,322),(225,327),(275,352),(375,374),(411,431),(517,442),(600,360),(668,349),(719,321),(794,304),(840,278),(900,253)],'#5a9e93','#cfe9da',.23)
svg.append('<g fill="#276f69" transform="translate(783,301)"><path d="M-1 -99L0 -122L1 -99"/><circle cy="-108" r="2.5"/>')
for i in range(5):
 w=12+i*2.5;y=-88+i*18
 svg.append(f'<g transform="translate(0 {y})"><path d="M-{w} 19 V0 H{w} V19z M0 -14 Q{w} -2 {w*1.8} -5 Q{w*1.6} 0 {w} 1 H-{w} Q-{w*1.6} 0 -{w*1.8} -5 Q-{w} -2 0 -14Z M-{w*1.38} 8h{2.76*w}v2h-{2.76*w}Z"/>')
 for j in range(-2,3):svg.append(f'<rect x="{j*w*.39-1}" y="2" width="2.5" height="5" fill="#d3e6cb"/>')
 svg.append('</g>')
svg.append('</g>')
mountain(4,[(0,319),(35,310),(68,329),(119,343),(129,358),(224,385),(317,432),(562,437),(646,397),(688,377),(731,322),(781,300),(837,290),(875,273),(900,257)],'#317f74','#95c9b3',.41)
mountain(5,[(0,337),(37,354),(104,387),(159,399),(217,436),(645,448),(722,407),(786,389),(853,338),(900,333)],'#186158','#4f9884',.68)
svg.append('<path filter="url(#paper)" opacity=".066" d="M0 0H900V420H0z"/></svg>')
Path('dist/landscape.svg').write_text(''.join(svg))
