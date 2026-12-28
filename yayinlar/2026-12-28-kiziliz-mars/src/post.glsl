#version 330
in vec2 uv;out vec4 pixel;
uniform sampler2D colbuf,zbuf;
uniform mat4 inv;
uniform vec3 eye,sun;
uniform int mars;
uniform float tm;
float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
float surf(vec2 p){
 vec2 b=floor(p),d=fract(p);d=d*d*(3.-2.*d);
 return mix(mix(hash(b),hash(b+vec2(1,0)),d.x),mix(hash(b+vec2(0,1)),hash(b+1.),d.x),d.y);
}
float cloud(vec2 p){
 float f=0.,s=.56;
 for(int i=0;i<7;i++){f+=surf(p)*s;s*=.52;p=mat2(1.63,1.14,-1.14,1.63)*p+4.68;}
 return f;
}
vec3 orbit(vec3 r) {
 vec3 ctr=vec3(-.28,.77,-.76);
 float dist=dot(r,ctr); float q=1.-dot(ctr,ctr)+dist*dist;
 vec3 space=vec3(.001,.0018,.003)+vec3(.28)*smoothstep(.999,1.,hash(floor(gl_FragCoord.xy*.83)));
 if(dist<0.)return space;
 float edge=exp(-abs(q)*44.);
 if(q<0.)return space+edge*vec3(.53,.17,.045);
 vec3 n=normalize((dist-sqrt(q))*r-ctr);
 vec2 st=n.xy*6.+vec2(tm*.014,0.);
 float f=cloud(st+cloud(st*4.)*.6);
 float cracks=pow(1.-abs(2.*cloud(st*19.)-1.),5.);
 vec3 al=mix(vec3(.105,.034,.013),vec3(.76,.295,.115),smoothstep(.23,.88,f))*(.72+.44*cracks);
 float sunlit=smoothstep(-.24,.46,dot(n,normalize(vec3(-.86,-.32,.61))));
 return al*(.034+1.7*sunlit)+vec3(.82,.33,.12)*edge*(.2+sunlit);
}
float z(vec2 p){return .025/max(.000018,1.-texture(zbuf,p).r);}
vec3 grade(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){
 vec3 c=texture(colbuf,uv).rgb;
 float d=z(uv);vec2 tex=1./vec2(textureSize(zbuf,0));
 vec4 farPt=inv*vec4(uv*2.-1.,.6,1);
 vec3 ray=normalize(farPt.xyz/farPt.w-eye);
 float si=max(dot(ray,sun),0.);
 if(texture(zbuf,uv).r>.999999){
 if(mars==2){c=orbit(ray);}
 else if(mars==1){
 c=mix(vec3(.92,.51,.3),vec3(.22,.135,.115),smoothstep(-.05,.95,ray.z));
 c+=vec3(.55,.49,.51)*pow(si,32.)+vec3(1.1,1.,.99)*pow(si,450.)+vec3(4.)*smoothstep(.99986,.99993,si);
 }else{c=mix(vec3(.016,.023,.033),vec3(.105,.156,.195),1.-length(uv-.52)*1.5);}
 }else{
 float occlusion=0.;
 float ang=hash(gl_FragCoord.xy)*6.2832;
 vec2 step=tex*clamp(144./d,3.,85.);
 for(int i=1;i<=18;i++){
 float r=float(i)/18.;
 ang+=2.4;vec2 delta=vec2(cos(ang),sin(ang))*r*r*step;
 float z1=d-z(uv+delta),z2=d-z(uv-delta);
 float occ=smoothstep(.001,.015,z1+z2)*(1.-smoothstep(.045,.34,max(abs(z1),abs(z2))));
 occlusion+=occ;
 }
 c*=exp(-occlusion*.086*(1.-smoothstep(9.,20.,d)));
 }
 if(mars==1){
 c+=.14*pow(si,8.)*vec3(1.,.76,.52);
 if(tm>22.&&tm<41.){
 float k=smoothstep(22.,33.,tm)*(1.-smoothstep(35.,41.,tm));
 float a=cloud(uv*vec2(5.,9.)+vec2(tm*1.5,tm*.24));
 float h=smoothstep(.7,.04,uv.y-.32*a);
 c=mix(c,vec3(.72,.38,.18),k*h*a*.97);
 }
 }
 c=grade(c*((mars==1?.81:.94)-.5*dot(uv-.5,uv-.5)));
 c=pow(c,vec3(.4545));c+=(hash(gl_FragCoord.xy+tm)-.5)*.013;
 pixel=vec4(c,1);
}
