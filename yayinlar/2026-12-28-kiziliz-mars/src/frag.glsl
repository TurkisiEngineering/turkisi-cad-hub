#version 330
in vec3 col,N,P;
flat in float mode;
out vec4 c;
uniform mat4 light;
uniform sampler2D sunmap;
uniform vec3 eye,sun;
uniform float fog;
uniform int mars;
float h(vec3 p){
 p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);
}
float noise(vec3 p){
 vec3 f=fract(p);p=floor(p);f=f*f*(3.-2.*f);vec2 a=vec2(1,0);
 return mix(mix(mix(h(p),h(p+a.xyy),f.x),mix(h(p+a.yxy),h(p+a.xxy),f.x),f.y),mix(mix(h(p+a.yyx),h(p+a.xyx),f.x),mix(h(p+a.yxx),h(p+1.),f.x),f.y),f.z);
}
float vis(vec3 n){
 vec4 p=light*vec4(P+n*.0018,1);vec3 uv=p.xyz*.5+.5;
 if(any(greaterThan(abs(uv-.5),vec3(.498))))return 1.;
 float s=0.;
 vec2 dt=1./vec2(textureSize(sunmap,0));
 for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++)
 s+=smoothstep(-.00005,.00005,texture(sunmap,uv.xy+vec2(i,j)*dt).r-uv.z+.00012);
 return s/9.;
}
void main(){
 vec3 v=normalize(eye-P),n=normalize(N);
 if(dot(v,n)<0.)n=-n;
 float dist=length(eye-P);
 vec3 al=pow(col,vec3(2.12));
 float rough=mode;
 if(mode>9.&&mode<11.){
 vec3 pc=P*vec3(1,1,3.4);
 float f=noise(pc*1.9)*.35+noise(pc*14.)*.26+noise(pc*91.)*.21+noise(pc*470.)*.18;
 al*=.27+1.45*f;
 al*=1.+.18*sin(P.z*110.+noise(P*6.)*3.);
 n=normalize(n+.22*vec3(noise(pc*49.)-.5,noise(pc*44.)-.5,noise(pc*64.)-.5));
 rough=.93;
 }
 float ao=mode>9.?1.:clamp(.5+.6*P.z,.42,1.);
 float a=max(dot(n,sun),0.),u=dot(n,v),shadow=vis(n);
 vec3 H=normalize(v+sun);
 vec3 ambient=mars==1?mix(vec3(.34,.149,.075),vec3(.31,.30,.285),n.z*.5+.5):mix(vec3(.095,.12,.15),vec3(.44,.55,.65),n.z*.5+.5);
 vec3 direct=mars==1?vec3(1.75,1.34,1.06):vec3(1.5,1.36,1.27);
 vec3 spec=vec3(pow(max(0.,dot(n,H)),mix(155.,8.,rough))*(1.-rough)*1.8);
 vec3 C=(al*ambient*ao)+(al*a+spec)*direct*shadow;
 vec3 R=reflect(-v,n);
 float edge=pow(1.-abs(u),4.);
 C+=vec3(.64,.82,1.)*(.2+edge)*max(0.,1.-rough)*(.35+.65*smoothstep(-.12,.14,R.z));
 C+=max(dot(n,normalize(vec3(-.65,.35,.1))),0.)*vec3(.25,.34,.48)*(.42+edge)*(1.-rough);
 if(mode>11.)C=al*2.5;
 if(mars==1)C=mix(C,vec3(.78,.42,.24),1.-exp(-max(dist-4.,0.)*fog));
 c=vec4(C,1.);
}
