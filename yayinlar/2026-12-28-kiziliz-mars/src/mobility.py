"""KIZILİZ, D05. Açık ve kilitli durum. mm, derece, ileri X, sol Y."""
from math import pi, sin, cos

STROKE=100
P=(0,0,850)
def ring(x,z,r,count=32):
    # Circumscribe the circular journal, leaving no polygon/journal overlap.
    return [(x+r*cos(i*2*pi/count)/cos(pi/count),z+r*sin(i*2*pi/count)/cos(pi/count)) for i in range(count)]

def build(m):
    m.joint('LIFT','BODY',P,(0,0,1),0,STROKE,'slider')
    m.joint('D_PIN','LIFT',P,(1,0,0),-20,20)
    def pin(g,n,mt,a,b,r,h=0):
        m.cyl(g,n,mt,(a,0,850),(b,0,850),r,h)
    # Bevel pitch planes meet along 45 degree generators. Tooth contact is
    # imposed by motion links, not solids. The relieved backs carry indexing.
    m.cone('D_PIN','Ara konik pinyon','steel',(26,0,850),(50,0,850),25.8,49.8)
    pin('D_PIN','Pinyon mili','ti',50,104,17)
    pin('LIFT','Pinyon rulmanı','steel',60,90,26,17)
    pin('LIFT','Pinyon yuvası','black',60,90,34,26)
    pin('D_PIN','Pinyon somunu','copper',90,100,22,17)
    # Two symmetric ties to the stationary-in-rotation shaft housings.
    for sd,s in [('L',1),('R',-1)]:
        bg='B_'+sd
        def pt(x,d,z):return (x,s*d,z)
        def cyl(g,n,mt,x,z,d1,d2,r,ri=0):
            m.cyl(g,n,mt,pt(x,d1,z),pt(x,d2,z),r,ri)
        def box(g,n,mt,x,d,z,dx,dy,dz):
            m.box(g,n,mt,pt(x,d,z),(dx,dy,dz))
        def plate(g,n,mt,a,b,loop,holes=()):
            def loop3(points):return [pt(x,a,z) for x,z in points]
            m.poly(g,n,mt,loop3(loop),(0,s*(b-a),0),[loop3(h) for h in holes])
        m.joint(sd,'LIFT',pt(0,835,850),(0,1,0),-20,20)
        m.joint(bg,sd,pt(-550,867,610),(0,1,0),-25,25)
        # Mobilized bridge between the two guide carriages. Shaft bearings
        # sit inside torque tubes, with central transfer gear behind them.
        m.cone(sd,'Eş konik yan dişli','steel',pt(0,26,850),pt(0,50,850),25.8,49.8)
        cyl(sd,'İçi boş yarım mil','ti',0,850,50,848,23,16)
        cyl(sd,'Dişli sırtı','black',0,850,50,57,43,23)
        cyl('LIFT','İç mafsal yatağı','steel',0,850,70,99,34,23)
        cyl('LIFT','Denge mili borusu','alu',0,850,70,753,43,34)
        cyl('LIFT','Ana mil iç yatağı','steel',0,850,724,753,34,23)
        cyl('LIFT','Ana mil dış yatağı','steel',0,850,753,791,44,23)
        cyl('LIFT','Toz labirenti','black',0,850,791,795,39,23)
        # Tie bridge uses split blocks and a cross strap tangent to the shaft
        # housings via milled polygon profiles.
        box('LIFT','Köprü taşıyıcı pabucu','ti',57,83,850,28,22,35)
        box('LIFT','Pinyon bağlantı kulağı','ti',75,53,850,19,38,24)
        box('LIFT','Gövde bağlantı nervürü','ti',75,83,850,8,22,24)
        for direction in (-1,1):
            x=direction*120
            box('BODY','Kızak sırtı','alu',x,723,900,20,46,262)
            box('BODY','Doğrusal kılavuz','ti',direction*99,746,900,22,32,262)
            box('BODY','Kapalı tutucu dudak','black',direction*96,776.5,900,16,29,262)
            box('LIFT','Kızak burcu','steel',direction*82,770,850,12,34,108)
            box('BODY','Açık konum dayaması','copper',direction*82,770,785,12,34,22)
            for z in (790,1010):
                cyl('BODY','Ray ankraj başı','steel',x,z,746,754,8)
        plate('LIFT','Kilitli mafsal arabası','ti',753,787,
              [(-76,795),(76,795),(76,905),(-76,905)],[ring(0,850,44.1)])
        # Non-rotating lead screw; a captive powered nut follows the bridge.
        # Its rotor, like the wheel reducer, is represented by the cartridge.
        m.cyl('BODY','Açılma vidası','steel',pt(64,716,796),pt(64,716,990),7)
        box('BODY','Alt vida yatağı','alu',78,716,784,64,28,24)
        box('BODY','Üst vida yatağı','alu',78,716,1002,64,28,24)
        m.poly('LIFT','Döner somun kartuşu','black',
               [pt(49,701,827),pt(79,701,827),pt(79,730,827),
                pt(75,753,827),pt(53,753,827),pt(49,730,827)],(0,0,46),
               [[pt(a,b,827) for a,b in ring(64,716,7.1,20)]])
        m.cyl('LIFT','Somun kaması','copper',pt(64,716,873),pt(64,716,884),13,7)
        # Main rocker and bogie are independent planar structural webs in
        # separate lateral planes, stiffened along their outer edges.
        rweb=[(-617,644),(-579,554),(-515,550),(-315,683),(-25,780),
              (325,754),(702,679),(1028,555),(1164,555),(1164,636),
              (735,785),(345,887),(23,920),(-100,903),(-380,787)]
        plate(sd,'Rocker ana gövdesi','white',795,851,rweb,
              [ring(0,850,44.1),ring(-550,610,30.1),
               [(68,808),(349,784),(606,734),(335,858),(73,886)],
               [(-479,682),(-296,720),(-107,801),(-123,854),(-342,756)]])
        plate(sd,'Üst kuşak','carbon',851,860,
              [(65,895),(339,867),(733,766),(1138,627),(1138,638),(732,779),(340,882),(65,911)])
        plate(sd,'Denge kolu renk işareti','copper',851,859,
              [(740,699),(948,621),(948,641),(740,721)])
        cyl(sd,'Poyra adaptörü','ti',0,850,795,848,44,23)
        cyl(sd,'Ana mafsal dış kapak','black',0,850,851,867,59)
        cyl(sd,'Mafsal konum kodlayıcısı','copper',0,850,867,877,36)
        for k in range(6):
            t=k*pi/3
            cyl(sd,'Kapak cıvatası','steel',48*cos(t),850+48*sin(t),867,876,5)
        cyl(sd,'Bogie aks adaptörü','ti',-550,610,795,851,30,18)
        cyl(sd,'Bogie aksı','steel',-550,610,795,924,18,10)
        cyl(sd,'Aks omzu','black',-550,610,851,855,26,18)
        bweb=[(-1162,555),(-1033,555),(-571,550),(-423,498),(-46,243),
              (35,243),(58,319),(10,395),(-397,630),(-535,669),(-724,661),(-1162,628)]
        plate(bg,'Bogie denge kirişi','alu',855,915,bweb,
              [ring(-550,610,36.1),
               [(-1040,582),(-697,581),(-644,631),(-979,615)],
               [(-421,532),(-102,330),(-84,381),(-392,588)]])
        plate(bg,'Bogie sırt takviyesi','carbon',915,923,
              [(-1124,608),(-730,640),(-629,645),(-628,660),(-730,657),(-1124,625)])
        plate(bg,'Bogie kolu işareti','copper',915,923,
              [(-363,519),(-191,411),(-191,430),(-363,539)])
        for a,b in [(855,878),(892,915)]:
            cyl(bg,'Bogie açılı temas yatağı','steel',-550,610,a,b,36,18)
        cyl(bg,'Rulman ayırma bileziği','ti',-550,610,878,892,28,18)
        cyl(bg,'Bogie toz kapağı','black',-550,610,915,924,45,18)
        cyl(sd,'Bogie mil somunu','copper',-550,610,924,934,25)
        # Four independently steered knuckles. Central drive uses a fixed boss.
        for idx,x,offset in [(0,1100,823),(1,0,885),(2,-1100,885)]:
            parent=sd if idx==0 else bg
            g=bg
            if idx!=1:
                g='ST'+sd+str(idx)
                m.joint(g,parent,pt(x,offset,510),(0,0,1),-12,12)
                def vert(h,n,mt,a,b,r,ri=0):
                    m.cyl(h,n,mt,pt(x,offset,a),pt(x,offset,b),r,ri)
                vert(parent,'Dümen statoru','black',513,555,43,23)
                vert(parent,'Dümen redüktörü','alu',482,513,42,23)
                vert(parent,'Kral pim yatağı','steel',467,482,36,23)
                vert(g,'Kral pim','ti',457,555,23)
                vert(g,'Yön kodlayıcı halkası','copper',457,467,32,23)
                plate(g,'Dümen çatalı','white',offset-29,offset+29,
                      [(x-60,268),(x-48,241),(x+48,241),(x+60,268),(x+38,457),(x-38,457)])
                box(g,'Çatal takviyesi','carbon',x,offset-33,374,41,8,143)
                cyl(g,'Çatal adaptörü','ti',x,300,offset+29,915,53)
            # Cartridge stator fixed to fork. The outer sleeve, rotating with
            # wheel group, receives the drive flange inside its 84 mm bore.
            wheel='W'+sd+str(idx)
            cyl(g,'Sürüş motoru sargısı','copper',x,300,915,955,44,23)
            cyl(g,'Motor muhafazası','black',x,300,915,955,56,44)
            cyl(g,'Planet kademe dış gövdesi','alu',x,300,955,982,52,23)
            cyl(g,'Poyra labirent contası','ti',x,300,982,995,39,23)
            cyl(g,'İçi boş sabit muylu','ti',x,300,915,1155,23,15)
            cyl(g,'İç rulman','steel',x,300,995,1020,42,23)
            cyl(g,'Dış rulman','steel',x,300,1125,1155,42,23)
            cyl(wheel,'Tork şaftı','steel',x,300,915,1170,14)
            cyl(wheel,'Tahrik flanşı','ti',x,300,1170,1199,42)
            cyl(g,'Rulman ara parçası','alu',x,300,1020,1125,26,23)
