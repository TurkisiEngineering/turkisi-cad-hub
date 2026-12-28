#version 330
in vec3 position,normal,base,delta;
in float gid,finish;
uniform mat4 vp;
uniform mat4 joints[112];
uniform float separate;
out vec3 col,N,P;
flat out float mode;
void main(){
 mat4 M=joints[int(gid+.1)];
 vec3 p=position;
 p+=separate*delta;
 vec4 wp=M*vec4(p,1);
 gl_Position=vp*wp;col=base;N=mat3(M)*normal;P=wp.xyz;mode=finish;
}
