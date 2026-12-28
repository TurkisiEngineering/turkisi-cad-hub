'use strict';
(()=>{
const $=id=>document.getElementById(id),stage=$('stage'),D=window.KZ,T=window.THREE;
const V=(...a)=>new T.Vector3(...a),mat=()=>new T.Matrix4(),trans=v=>mat().makeTranslation(v.x,v.y,v.z),rad=Math.PI/180,
rot=(axis,angle)=>mat().makeRotationAxis(V(...axis),angle*rad),fmt=(n,d=1)=>n.toLocaleString('tr-TR',{maximumFractionDigits:d,minimumFractionDigits:d});
try{
if(!T||!D)throw Error('model.js ile three.min.js aynı klasörde bulunmalı.');
const names={body:'Taşıyıcı gövde',mobility:'Rocker-bogie',wheels:'Petek tekerlekler',mast:'Keşif direği',arm:'Robot kol',drone:'Mini hava aracı',sky:'Sky Crane'};
const labels={MAST:'Direk katlama',PAN:'Başlık azimutu',TILT:'Başlık eğimi',A1:'Omuz yönü',A2:'Omuz yükselişi',A3:'Dirsek',A4:'Bilek',A5:'Takım dönüşü',L:'Sol rocker',R:'Sağ rocker',B_L:'Sol bogie',B_R:'Sağ bogie',D_PIN:'Diferansiyel pinyonu',STL0:'Sol ön dümen',STL2:'Sol arka dümen',STR0:'Sağ ön dümen',STR2:'Sağ arka dümen',WL0:'Sol ön teker',WL1:'Sol orta teker',WL2:'Sol arka teker',WR0:'Sağ ön teker',WR1:'Sağ orta teker',WR2:'Sağ arka teker',LIFT:'Süspansiyon kızağı',UAV:'Hava aracı askısı',SHIELD:'Koruyucu kalkan',ROT1:'Alt rotor',ROT2:'Üst rotor',SKY:'İniş kademesi',DR0:'Sağ tambur',DR1:'Sol tambur',DR2:'Arka tambur',HGA_AZ:'Anten azimutu',HGA_EL:'Anten yükselişi'};
const maxStroke=8*Math.sin(3*rad),isStroke=g=>/^R[12](S|P[012])$/.test(g),isPitch=g=>/^R[12][AB]$/.test(g),isSpin=g=>/^(ROT[12]|R[12]T)$/.test(g);
for(const i of [1,2]){
 const pre='R'+i,side=i===1?'Alt':'Üst';
 for(const [key,text] of Object.entries({A:'hatve A',B:'hatve B',S:'kumanda tablası',T:'döner tabla',P0:'piston 1',P1:'piston 2',P2:'piston 3'}))labels[pre+key]=side+' '+text;
}
const renderer=new T.WebGLRenderer({alpha:true,antialias:true,powerPreference:'high-performance'}),canvas=renderer.domElement,scene=new T.Scene(),camera=new T.PerspectiveCamera(33,1,2,1e5);
renderer.setPixelRatio(Math.min(devicePixelRatio,1.65));renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
stage.appendChild(canvas);camera.up.set(0,0,1);
const sky=new T.HemisphereLight(0xe6f5ff,0xffd2b1,1.62);sky.position.set(0,0,1);scene.add(sky);
function light(color,x,y,z,s){const l=new T.DirectionalLight(color,s);l.position.set(x,y,z);scene.add(l)}
light(0xffeddb,3,-4,6,2.64);light(0xc6e4ff,-2,3,2,2.1);light(0xfad8c2,2,4,-1,.55);
const axes=new T.GridHelper(16000,64,0x668997,0x586e7b);axes.rotation.x=Math.PI/2;axes.position.z=-5;axes.material.transparent=true;axes.material.opacity=.18;axes.material.depthWrite=false;scene.add(axes);
const shapes={},materials={},batches=new Map(),parts=D.parts,syskeys=Object.keys(names),wheels=['WL0','WL1','WL2','WR0','WR1','WR2'];
for(const [k,b64] of Object.entries(D.mesh)){
 const s=atob(b64),bytes=new Uint8Array(s.length);for(let i=0;i<s.length;i++)bytes[i]=s.charCodeAt(i);
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(bytes.buffer),3));g.computeVertexNormals();g.computeBoundingBox();shapes[k]=g;
}
for(const [k,hex] of Object.entries(D.palette))materials[k]=new T.MeshStandardMaterial({color:'#'+hex,roughness:({glass:.1,cyan:.14,steel:.34,gold:.4})[k]||.63,metalness:['steel','alu','niti','gold','ti'].includes(k)?.32:.06,side:T.DoubleSide});
for(const [i,p] of parts.entries()){
 p.n=i+1;p.base=mat().set(...p.T.flat());p.center=V().setFromMatrixPosition(p.base);
 p.geom=shapes[p.id];p.box=p.geom.boundingBox.clone().applyMatrix4(p.base);p.m=mat();
 const key=p.id+'/'+p.mat;if(!batches.has(key))batches.set(key,{items:[]});p.batch=batches.get(key);p.batch.items.push(p);
}
for(const b of batches.values()){
 const p=b.items[0];b.obj=new T.InstancedMesh(p.geom,materials[p.mat],b.items.length);
 b.obj.userData.batch=b;b.obj.frustumCulled=false;b.obj.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(b.obj);
}
const rocks=[],rockMat=new T.MeshStandardMaterial({color:'#9a5a3b',roughness:.94});
function rock(x,y,z,a,b,c){const m=new T.Mesh(new T.SphereGeometry(1,36,22),rockMat);m.scale.set(a,b,c);m.position.set(x,y,z);m.visible=false;scene.add(m);return m}
for(const [x,y,a,b,c] of D.road.rocks)rocks.push(rock(x,y,0,a,b,c));
const [rx,ry,rz,r]=D.arm.rock,core=rock(rx,ry,rz,r,r,r);
const path3D=new T.Line(new T.BufferGeometry().setFromPoints(D.flight.map(f=>V(1000*f.x,1000*f.y,1000*f.z+190))),new T.LineBasicMaterial({color:0x81ead7,transparent:true,opacity:.62}));
path3D.visible=false;scene.add(path3D);
const hook=new T.Mesh(new T.CylinderGeometry(1.5,1.5,1,9),materials.steel);hook.rotation.x=Math.PI/2;hook.visible=false;scene.add(hook);
const slider=Object.keys(labels);for(const g of slider){const el=document.createElement('option');el.textContent=labels[g];el.value=g;$('list').append(el)}
const transportPose={MAST:-90,PAN:0,TILT:0,A1:0,A2:0,A3:0,A4:0,A5:0};
const lockNote=document.createElement('div');lockNote.className='hint';lockNote.id='transportLock';lockNote.setAttribute('role','status');
lockNote.textContent='Sky Crane görünürken direk ve kol taşıma konumunda kilitlenir. Hareket için Yüzey’i seçin.';
$('limits').after(lockNote);
const locked=g=>enabled.has('sky')&&Object.hasOwn(transportPose,g);
let enabled=new Set(),q={},explode=0,cut=-1,selected=null,bounds=new T.Box3(),piece=false,clipPlane=new T.Plane(),manual=true,play=false,u=0,previous=0,base=mat(),zero=V(),dirty=true,dying=false;
let a=-.89,e=.36,dist=7000,target=V(0,0,1050);
let fixed={},postCut=false,span=null,hubIndex=1;
const visible=p=>enabled.has(p.sys)&&!(postCut&&p.group==='LINES'&&['Yük halatı','Elektrik göbek hattı'].includes(p.name));
const pivot=(axis,deg,z)=>trans(V(0,0,z)).multiply(rot(axis,deg)).multiply(trans(V(0,0,-z)));
const info=(phase,...data)=>{$('readout').innerHTML='<b>'+phase+'</b>'+data.map(x=>'<span>'+x+'</span>').join('')};
const systems={};
for(const key of syskeys){
 const box=document.createElement('div');box.className='sys';
 box.innerHTML='<input type="checkbox" aria-label="'+names[key]+' görünürlüğü"><button>'+names[key]+'</button><span>'+parts.filter(p=>p.sys===key).length+'</span>';
 const [check,btn]=box.children;systems[key]=check;
 btn.onclick=()=>preset([key],names[key]);
 check.onchange=()=>{pause();stopDemo();if(check.checked)enabled.add(key);else enabled.delete(key);
  if(!enabled.size){enabled.add(key);check.checked=true}
  select(null);update();fit()};
 $('systems').append(box);
}
function resize(){
 let w=stage.clientWidth,h=stage.clientHeight;
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();
 if(!bounds.isEmpty()){
  const mode=$('scenario').value;
  if(!manual&&mode==='flight')flight(u,true);
  else if(!manual&&mode==='hub')headView();
  else if(!manual&&mode==='release')release(u);
  else if(!manual&&mode==='descent')animate();
  else fit()
 }
 dirty=true
}
new ResizeObserver(resize).observe(stage);resize();
function cameraPosition(){
 const unit=V(Math.cos(a)*Math.cos(e),Math.sin(a)*Math.cos(e),Math.sin(e));camera.position.copy(target).addScaledVector(unit,dist);
 camera.lookAt(target);camera.near=Math.max(.3,dist/1200);camera.far=Math.max(1e5,dist*4);camera.updateProjectionMatrix();camera.updateMatrixWorld()
}
function fit(){
 if(bounds.isEmpty())return;
 const sphere=bounds.getBoundingSphere(new T.Sphere());target.copy(sphere.center);
 const v=Math.tan(rad*camera.fov/2),h=v*camera.aspect;
 const dir=V(Math.cos(a)*Math.cos(e),Math.sin(a)*Math.cos(e),Math.sin(e)),right=V().crossVectors(V(0,0,1),dir).normalize(),up=V().crossVectors(dir,right);
 let requested=0;
 for(const p of parts)if(visible(p)){
  const b=p.geom.boundingBox;
  for(let i=0;i<8;i++){
   const o=V(i&1?b.min.x:b.max.x,i&2?b.min.y:b.max.y,i&4?b.min.z:b.max.z).applyMatrix4(p.m).sub(target);
   requested=Math.max(requested,o.dot(dir)+Math.max(Math.abs(o.dot(right))/h*1.13,Math.abs(o.dot(up))/v*1.37))
  }
 }
 dist=Math.max(80,requested);target.addScaledVector(up,camera.aspect<.85?-.018*dist:-.046*dist);dirty=true;
}
function setJoint(g,x){
 if(locked(g))return;
 const {limits}=D.joints[g];q[g]=Math.min(limits[1],Math.max(limits[0],x));
 if(['L','R','D_PIN'].includes(g)){q.L=(g==='L'?1:-1)*q[g];q.R=q.D_PIN=-q.L}
 if(isSpin(g)){
  q.ROT1=q.R1T=(g==='ROT1'||g==='R1T'?1:-1)*q[g];
  q.ROT2=q.R2T=-q.ROT1;
 }
 if(isPitch(g)||isStroke(g)){
  const t=isPitch(g)?q[g]:Math.asin(Math.max(-maxStroke,Math.min(maxStroke,q[g]))/8)/rad;
  for(const pre of ['R1','R2']){
   q[pre+'A']=q[pre+'B']=t;
   for(const suffix of ['S','P0','P1','P2'])q[pre+suffix]=8*Math.sin(rad*t)
  }
 }
 if(g==='SKY'||g.startsWith('DR')){
  const factor=180/(75*Math.PI);q.SKY=g==='SKY'?q[g]:q[g]/factor;q.DR0=q.DR1=q.DR2=q.SKY*factor
 }
}
function compose(){
 const map={BODY:base,...fixed};
 function solve(g){
  if(map[g])return map[g];const j=D.joints[g],value=q[g]||0,P=V(...j.p);let M=mat();
  if(value){
   if(j.kind==='slider')M=trans(V(...j.axis).multiplyScalar(value));
   else M=trans(P).multiply(rot(j.axis,value)).multiply(trans(P.negate()))
  }
  return map[g]=solve(j.parent).clone().multiply(M)
 }
 for(const g in D.joints)solve(g);return map
}
function showCut(){renderer.clippingPlanes=cut<0?[]:[clipPlane];$('plane').disabled=cut<0;
 for(const b of $('clip').children)b.classList.toggle('on',+b.dataset.cut===cut);
 if(cut>=0){
  const lo=bounds.min.getComponent(cut),hi=bounds.max.getComponent(cut),n=V().setComponent(cut,cut===1?1:-1),z=lo+(hi-lo)*$('plane').value/100;
  clipPlane.set(n,-n.getComponent(cut)*z);$('cutValue').textContent=fmt(z,0)+' mm'
 }else $('cutValue').textContent='—';dirty=true
}
function sync(){
 for(const s in systems)systems[s].checked=enabled.has(s);
 const g=$('list').value,j=D.joints[g],unit=j.kind==='slider'?' mm':'°',input=$('slide');
 input.disabled=locked(g);lockNote.hidden=!enabled.has('sky')&&!(manual&&['UAV','SHIELD'].includes(g));
 lockNote.textContent=manual&&['UAV','SHIELD'].includes(g)?'Kalkanın üzerinde 0,5 mm pay bırakılır. Tam indirme için Drone bırakma senaryosunu kullanın.':'Sky Crane görünürken direk ve kol taşıma konumunda kilitlenir. Hareket için Yüzey’i seçin.';
 const limits=g==='UAV'&&manual?[0,42.5+(q.SHIELD||0)]:isStroke(g)?[-maxStroke,maxStroke]:j.limits;
 [input.min,input.max]=limits;input.step=isStroke(g)?'any':isPitch(g)?.001:.1;input.value=q[g]||0;
 $('limits').innerHTML=limits.map(v=>'<span>'+fmt(v,isStroke(g)?3:0)+unit+'</span>').join('');
 $('angle').textContent=fmt(q[g]||0,isPitch(g)||isStroke(g)?3:1)+unit;$('joint').textContent=g+' ・ '+(j.kind==='slider'?'Doğrusal':'Döner');
 $('blade').hidden=!(isSpin(g)||isPitch(g)||isStroke(g));
 if(!$('blade').hidden)$('blade').innerHTML=['Hatve '+fmt(q.R1A||0,3)+'°','Δz '+fmt(q.R1S||0,3)+' mm','Alt '+fmt(q.ROT1||0)+'°','Üst '+fmt(q.ROT2||0)+'°'].map(s=>'<span>'+s+'</span>').join('');
 $('spread').value=Math.round(explode*100);$('ratio').textContent='%'+$('spread').value;
}
function update(){
 if(enabled.has('sky'))Object.assign(q,transportPose);
 if(manual)q.UAV=Math.min(q.UAV||0,42.5+(q.SHIELD||0));
 const maps=compose();bounds.makeEmpty();
 for(const b of batches.values())b.view=[];
 for(const p of parts){
  if(!visible(p))continue;
  p.m.copy(maps[p.group]).multiply(p.base);
  if(p.group==='LINES'&&q.SKY&&['Yük halatı','Elektrik göbek hattı'].includes(p.name)){
   const length=p.name==='Yük halatı'?620:720,d=span||V(0,0,q.SKY);
   p.m.elements[12]+=d.x/2;p.m.elements[14]+=d.z/2;
   p.m.elements[8]=d.x/length;p.m.elements[10]=1+d.z/length;
  }
  if(explode){
   const C=p.center.clone().sub(V(0,0,1000)),v=C.clone().multiplyScalar(.45).addScaledVector(C.normalize(),110);
   if(p.sys==='mast')v.z+=720;if(p.sys==='sky')v.z+=1150;if(p.sys==='drone')v.z-=650;
   if(p.sys==='arm')v.x+=760;if(p.sys==='wheels')v.y+=Math.sign(v.y)*590;
   if(p.sys==='mobility')v.y+=Math.sign(v.y)*245;
   const dim=p.geom.boundingBox.getSize(V());const key=dim.x<dim.y?(dim.x<dim.z?0:2):(dim.y<dim.z?1:2);
   v.setComponent(key,v.getComponent(key)+160*Math.sign(v.getComponent(key)||1));
   p.m.premultiply(trans(v.multiplyScalar(explode)))
  }
  const b=p.batch,i=b.view.length;b.obj.setMatrixAt(i,p.m);b.obj.setColorAt(i,new T.Color(p===selected?'#ff5725':'#ffffff'));b.view.push(p);
  bounds.union(p.geom.boundingBox.clone().applyMatrix4(p.m))
 }
 let count=0;
 for(const b of batches.values()){const m=b.obj;count+=b.view.length;m.count=b.view.length;m.visible=!!m.count;m.instanceMatrix.needsUpdate=true;if(m.instanceColor)m.instanceColor.needsUpdate=true;m.boundingSphere=null}
 $('count').textContent=fmt(count,0)+' / '+fmt(parts.length,0)+' parça  ·  '+enabled.size+' alt sistem';
 axes.visible=!explode&&enabled.size>1;sync();showCut();dirty=true
}
function select(p){
 selected=p;const dock=$('part');dock.hidden=!p;if(!p)return;
 $('list').value=slider.includes(p.group)?p.group:$('list').value;
 dock.innerHTML='<span class="tag">'+p.id+'　/　'+p.group+'　#'+p.n+'</span><b>'+p.name+'</b><span class="mut">'+D.materials[p.mat]+'</span><br><button class="text">Parçaya yaklaş</button>';
 dock.lastChild.onclick=()=>{const s=p.geom.boundingBox.clone().applyMatrix4(p.m).getBoundingSphere(new T.Sphere());target.copy(s.center);dist=Math.max(75,s.radius*5);dirty=true}
}
function pause(){play=false;$('play').textContent='▶'}
function stopDemo(){
 const leave=!manual;
 manual=true;base=mat();fixed={};postCut=false;span=null;
 for(const r of rocks)r.visible=false;core.visible=hook.visible=path3D.visible=false;
 $('readout').textContent='';$('status').textContent='—';
 if(leave){
  $('head').textContent=enabled.size===1?names[[...enabled][0]]:'Mafsal inceleme';
  q.UAV=q.SHIELD=0;
 }
 return leave
}
function preset(keys,title){
 pause();stopDemo();select(null);q={};explode=0;cut=-1;enabled=new Set(keys);$('head').textContent=title;u=0;$('time').value=0;$('status').textContent='—';
 a=-.87;e=.32;if(enabled.has('sky'))q.MAST=-90;
 $('list').value=({mast:'MAST',body:'HGA_AZ',sky:'SKY',mobility:'L',arm:'A1',drone:'SHIELD',wheels:'WL0'})[keys.length===1?keys[0]:'mast'];
 update();fit()
}
const surface=()=>preset(syskeys.filter(s=>s!=='sky'),'Mars keşif aracı'),all=()=>preset(syskeys,'İniş montajı');
$('home').onclick=surface;$('whole').onclick=$('all').onclick=all;$('reset').onclick=()=>{$('scenario').value='road';surface()};
$('menu').onclick=()=>document.querySelector('aside').classList.toggle('open');$('list').onchange=sync;
$('slide').oninput=()=>{
 pause();const mode=$('scenario').value,leave=stopDemo(),g=$('list').value;
 setJoint(g,+$('slide').value);update();if(g==='SKY'||g.startsWith('DR')||(leave&&mode!=='hub'))fit()
};
$('neutral').onclick=()=>{pause();stopDemo();q={};if(enabled.has('sky'))q.MAST=-90;update();fit()};
$('spread').oninput=()=>{pause();explode=$('spread').value/100;update();fit()};$('plane').oninput=showCut;
for(const b of $('clip').children)b.onclick=()=>{cut=+b.dataset.cut;$('plane').value=50;showCut()};
$('fit').onclick=fit;
for(const b of document.querySelectorAll('[data-view]'))b.onclick=()=>{[a,e]=({iso:[-.87,.32],top:[-Math.PI/2,1.57079],side:[-Math.PI/2,0],front:[0,0]})[b.dataset.view];fit()};
const duration={road:15,mast:9,descent:32,arm:18,release:11,flight:44,hub:12};
function smooth(v){v=Math.max(0,Math.min(1,v));return v*v*(3-2*v)}
function frameAt(frames,x){
 const pos=x*(frames.length-1),idx=Math.floor(pos),f=frames[idx],g=frames[Math.min(idx+1,frames.length-1)],out={};
 for(const [key,v] of Object.entries(f))out[key]=typeof v==='number'&&key!=='engines'?v+(g[key]-v)*(pos-idx):v;
 return out
}
function headView(){
 a=-1.15;e=.17;dist=Math.max(162,175/camera.aspect);
 target.set(0,0,hubIndex===1?473:549);dirty=true
}
function focus(i){
 hubIndex=i;preset(['drone'],i===1?'Alt rotor başlığı':'Üst rotor başlığı');$('scenario').value='hub';$('list').value='R'+i+'A';
 headView();sync()
}
$('lower').onclick=()=>focus(1);$('upper').onclick=()=>focus(2);
$('sortie').onclick=()=>start('flight');
function flight(x,init){
 const f=frameAt(D.flight,x),t=f.t,h=1000*f.z,C=V(f.x*1000,f.y*1000,h+190);
 // Dönme merkezi iniş pabuçlarının 190 mm üzerinde. Gövde ve kalkan yerlerinde kalır.
 base=trans(V(3000,0,0));fixed.SHIELD=trans(V(-4150,0,-245));
 fixed.UAV=trans(C).multiply(rot([0,0,1],f.yaw)).multiply(rot([0,1,0],f.pitch)).multiply(rot([1,0,0],f.roll)).multiply(trans(V(0,0,-485)));
 setJoint('R1A',f.collective_deg);setJoint('ROT1',f.spin%360);
 if(init){dist=Math.max(3150,2650/camera.aspect);a=-1.22;e=.32}
 target.copy(C);target.z-=dist*.033;
 path3D.visible=true;
 info('KOŞULLU UÇUŞ   /   '+(t<10?'DEVİRLENME':t<18?'YÜKSELİŞ':t<28?'KEŞİF':t<30?'ASKI':t<40?'İNİŞ':'YAVAŞLAMA'),
  fmt(f.z,2)+' m　'+fmt(f.rpm,0)+' dev/dak　'+fmt(f.power_W,0)+' W',
  'Hatve '+fmt(f.collective_deg,3)+'°　Δz '+fmt(q.R1S,3)+' mm',
  '2,242 kg　/　18,5 g/m³');
 $('status').textContent=fmt(t,1)+' s'
}
function landing(x){
 const f=frameAt(D.descent,x),t=f.t,payout=f.payout*1000,swing=payout*Math.sin(f.swing_deg*rad),z=f.z*1000,stageHeight=f.stage*1000;
 const tilt=pivot([0,1,0],f.pitch,2150),dx=f.dx*1000;
 const skyPose=trans(V(dx,0,stageHeight)).multiply(tilt);
 postCut=t>=D.events.release;
 base=t<D.events.payout?skyPose:trans(V(swing,0,z));fixed.SKY=skyPose;
 span=V(-swing,0,stageHeight-z);
 q.MAST=-90;setJoint('SKY',payout);setJoint('LIFT',100*(1-f.deploy));
 const phase=t<D.events.payout?'FRENLEME':t<D.events.extended?'ASKI AÇILIMI':t<D.events.touch?'ALÇALMA':!postCut?'TEMAS DENETİMİ':'AYRILMA';
 info(phase+'　/　'+f.engines+' MOTOR',
  (postCut?'Kademe '+fmt(f.stage,2):'Araç '+fmt(f.z,2))+' m　X '+fmt(f.dx,1)+' m',
  'Motor başına '+fmt(f.thrust,0)+' N　'+fmt(f.fuel,1)+' kg yakıt',
  postCut?'Halatlar kesildi':'Askı '+fmt(f.payout,2)+' m　Eğim '+fmt(f.pitch,1)+'°');
 $('status').textContent=fmt(t,1)+' s'
}
function release(x){
 const t=11*x,r=smooth((t-.45)/2),h=smooth((t-2.7)/2.6),drop=smooth((t-5.7)/1.98),b=smooth((t-7.92)/3),s=4150*h+3000*b;
 base=trans(V(s,0,0));fixed.SHIELD=trans(V(0,0,-245*r));
 fixed.UAV=trans(V(4150*h,0,-295*drop));
 setJoint('SHIELD',245*r);setJoint('UAV',295*drop);
 wheels.forEach(g=>setJoint(g,(s/300)/rad));
 hook.visible=drop>0&&drop<1;hook.position.set(4150,0,625-147.5*drop);hook.scale.y=295*drop;
 // Arka taraftan, iki tekerlek sırası arasından gövde altına bak.
 const wide=smooth((t-2.4)/1.1)-smooth((t-4.5)/1.1);
 target.set(4150*h,0,305-150*drop+110*wide);
 a=-3.00+1.08*wide+.4*b;e=-.02+.06*wide+.11*b;
 dist=Math.max(2090,1640/camera.aspect)+wide*3500+b*930;
 info(t<2.7?'KALKAN İNDİRME':t<5.7?'BIRAKMA ALANINA GEÇİŞ':t<7.92?'ASKI İNDİRME':'ARAÇ UZAKLAŞIYOR',
  'Kalkan '+fmt(q.SHIELD,0)+' mm　Askı '+fmt(q.UAV,0)+' mm','İlerleme '+fmt(s/1000,2)+' m');
 $('status').textContent=fmt(t,1)+' s'
}
function headMotion(x){
 const phase=x*2*Math.PI;
 setJoint('R1A',3*Math.sin(phase));setJoint('ROT1',360*x);
 info('YAVAŞ GÖSTERİM　/　SAF KOLEKTİF','Hatve '+fmt(q.R1A,3)+'°　Δz '+fmt(q.R1S,3)+' mm','Alt '+fmt(q.ROT1)+'°　Üst '+fmt(q.ROT2)+'°');
 $('status').textContent=fmt(12*x,1)+' s'
}
function sample(s,t){return s[Math.min(s.length-1,Math.round(t*(s.length-1)))]}
function animate(){
 const mode=$('scenario').value;let init=manual;
 if(init){
  stopDemo();manual=false;select(null);explode=0;cut=-1;q={};base=mat();enabled=mode==='hub'?new Set(['drone']):new Set(syskeys.filter(k=>mode==='descent'||k!=='sky'));
  for(const m of rocks)m.visible=mode==='road';core.visible=mode==='arm';
  $('head').textContent=$('scenario').selectedOptions[0].textContent;
  $('list').value=({road:'L',mast:'MAST',arm:'A2',descent:'SKY',flight:'R1A',hub:'R'+hubIndex+'A',release:'UAV'})[mode];
  a=-1.08;e=.26
 }
 if(mode==='road'){
  const f=sample(D.road.frames,u);
  setJoint('L',f.L);setJoint('B_L',f.B_L);setJoint('B_R',f.B_R);
  wheels.forEach((g,i)=>setJoint(g,f.spin[i]));
  rocks.forEach((m,i)=>m.position.x=D.road.rocks[i][0]-f.x);
  base=trans(V(0,0,f.z)).multiply(rot([0,1,0],f.pitch)).multiply(rot([1,0,0],f.roll));
  $('status').textContent=fmt(f.x/1000,2)+' m'
 }else if(mode==='arm'){
  const f=sample(D.arm.frames,u);f.q.forEach((x,i)=>setJoint('A'+(i+1),x));$('status').textContent=fmt(f.t,0)+' s'
 }else if(mode==='mast'){
  setJoint('MAST',-90+90*Math.min(1,u*3));const phase=Math.max(0,u-1/3)*Math.PI*3;setJoint('PAN',95*Math.sin(phase));setJoint('TILT',14*(1-Math.cos(phase)));$('status').textContent=fmt(q.PAN,0)+'°'
 }else if(mode==='flight')flight(u,init);
 else if(mode==='release')release(u);
 else if(mode==='hub')headMotion(u);
 else landing(u);
 $('time').value=u*1000;update();
 if(mode==='descent'){
  if(postCut){
   target.set(0,0,2150).applyMatrix4(fixed.SKY);dist=Math.max(12700,9200/camera.aspect);target.z-=dist*.04;
  }else fit();
  axes.visible=base.elements[14]<9000;
 }else if(init){
  if(mode==='hub')headView();
  else if(mode==='release')dirty=true;
  else if(mode!=='flight'){fit();if(mode==='arm'){target.x=370;dist*=1.17}if(mode==='mast'){target.z=1020;dist*=1.18}}
 }
}
function start(name){pause();$('scenario').value=name;manual=true;u=0;animate()}
$('scenario').onchange=()=>start($('scenario').value);
function deepLink(){
 const key=location.hash.slice(1);
 if(Object.hasOwn(duration,key)){start(key);return}
 const system=key.startsWith('part-')?key.slice(5):'';
 if(Object.hasOwn(names,system))preset([system],names[system]);
 else surface()
}
window.addEventListener('hashchange',deepLink);
$('time').oninput=()=>{pause();u=$('time').value/1000;animate()};
$('play').onclick=()=>{if(play)pause();else{if(u>=1)u=0;animate();play=true;$('play').textContent='Ⅱ';previous=performance.now()}};
const ray=new T.Raycaster(),pointers=new Map();let drag=0;
function pick(x,y){
 const b=canvas.getBoundingClientRect();ray.setFromCamera(new T.Vector2((x-b.x)/b.width*2-1,1-(y-b.y)/b.height*2),camera);
 const hit=ray.intersectObjects([...batches.values()].map(b=>b.obj).filter(m=>m.visible),false).find(h=>cut<0||clipPlane.distanceToPoint(h.point)>=0);
 select(hit?hit.object.userData.batch.view[hit.instanceId]:null);update()
}
canvas.oncontextmenu=e=>e.preventDefault();
canvas.onpointerdown=ev=>{canvas.setPointerCapture(ev.pointerId);pointers.set(ev.pointerId,[ev.clientX,ev.clientY]);drag=pointers.size>1?100:0};
canvas.onpointermove=ev=>{
 const p=pointers.get(ev.pointerId);if(!p)return;
 const x=ev.clientX,y=ev.clientY,dx=x-p[0],dy=y-p[1];drag+=Math.abs(dx)+Math.abs(dy);
 if(pointers.size>1){
  const other=[...pointers.entries()].find(([id])=>id!==ev.pointerId)[1];
  dist=Math.max(35,Math.min(30000,dist*Math.hypot(other[0]-p[0],other[1]-p[1])/Math.max(1,Math.hypot(other[0]-x,other[1]-y))))
 }else if(ev.buttons===2||ev.shiftKey){const v=V(-dx,dy,0).applyQuaternion(camera.quaternion);target.addScaledVector(v,dist*.59/stage.clientHeight)}
 else{a-=dx*.008;e=Math.max(-1.5707,Math.min(1.5707,e+dy*.008))}
 pointers.set(ev.pointerId,[x,y]);dirty=true
};
canvas.onpointerup=ev=>{if(drag<5&&ev.button===0)pick(ev.clientX,ev.clientY);pointers.delete(ev.pointerId)};
canvas.onpointercancel=e=>pointers.delete(e.pointerId);
canvas.onwheel=ev=>{ev.preventDefault();dist=Math.max(35,Math.min(30000,dist*Math.exp(ev.deltaY*.001)));dirty=true};
window.addEventListener('keydown',ev=>{if(ev.key==='Escape'){select(null);update()}});
function frame(now){
 if(play){u=Math.min(1,u+Math.max(0,now-previous)/1000/duration[$('scenario').value]);previous=now;animate();if(u>=1)pause()}
 if(dirty){cameraPosition();renderer.render(scene,camera);dirty=false}
 requestAnimationFrame(frame)
}
deepLink();$('notice').hidden=true;frame(performance.now());
}catch(err){$('notice').textContent='3B görünüm açılamadı. WebGL etkin bir tarayıcı kullanın. '+err.message;throw err}
})();
