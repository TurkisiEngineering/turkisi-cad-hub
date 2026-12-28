"""SARMAL bilingual machine-readable source, Turkish presentation. Run from any folder."""
from pathlib import Path
import csv,json,math,html
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from PIL import Image
import markdown
r=Path(__file__).resolve().parents[1]; out=r/'07_Rapor'
for f,fn in [('Book','arial.ttf'),('Heavy','arialbd.ttf')]:pdfmetrics.registerFont(TTFont(f,'C:/Windows/Fonts/'+fn))
pdfmetrics.registerFontFamily('Book',normal='Book',bold='Heavy')
ink='#0E373B';dark='#173E42';paper='#F6F3EA';copper='#B34F29';teal='#007B74';muted='#426063'
P=[]
def page(section,title,img,lead,body,source):P.append((section,title,img,lead,body,source))
page('01   /   ÜRÜN','SARMAL','Studio_close.png',
'Tek motor, iki ayrı temas anı.',
'''Bir kol mankene değdiğinde diğer kolun hareketini nasıl sürdürebiliriz? Tek bir telin iki ucunu kollara, ortasını hareketli bir makaraya verdik. Motor bu makarayı çeker. Sağ ve sol kolun çektiği tel miktarını temas ve yerel esneklik belirler.
İki uç birbirine kilitlenmez. Hedef, gövdeye önce omuzdan yaklaşan, sonra yan yüzeyi izleyen ve çekiş kalkınca açılabilen bir çift kol.
<b>Durum</b>   B2, destekli manken tezgâhı için sayısal tasarımdır. Fiziksel numune, kuvvet ölçümü veya insan deneyi yok. Enerjili tam montaj ile insan kullanımı onaylanmadı.''',
'Kapalı poz, 330 × 300 mm elipsin +40 mm kaçık çözümüdür. Manken görselde gizli. Kılıf temsili.')
page('02   /   ARAŞTIRMA','Önce temas, sonra uyum','Studio_open.png',
'30 araştırma notu, üç tasarım kararı.',
'''<b>Yön</b>   Fil hortumundaki asimetrik katlar ve ahtapot kolunda ilerleyen bükülme, mekanik olarak farklı bölgeleri ayrı ölçmeye yöneltti. Sarılma için üç bölgenin serbest hareketini ve temas sonrasını ayırdık.
<b>Paylaşım</b>   Sabit çift tambur eşit yol dayatır. Denge kirişi ikinci kola yol verir fakat açısal dayama ister. Yüzer makara kompakt bir doğrusal kızakla iki yana yol dağıtır. Sürtünme bu üstünlüğü azaltabilir.
<b>Bırakma</b>   HuggieBot deneyleri kullanıcı iradesine dikkat çekiyor. Sırt teması hiç kurulmazsa bile bırakma komutunun önceliği korunmalı. Endüstriyel temas tablolarından göğüs için güvenli eşik türetmedik.''',
'R01–R12, R19, R22. Mekanizma bir tasarım sentezidir. Yenilik ve faaliyet serbestisi değerlendirilmedi.')
page('03   /   SİSTEM','Bir dönüşün izlediği yol','Patlatilmis.png',
'680 × 705 × 325 mm   /   230 nominal katı',
'''<b>01</b>   Enkoderli 24 V redüktörlü motor, enerjilenince tutan kavrama ve tork ayırıcı üzerinden tek kat tamburu çevirir. Tahrik tamamen gövdenin arkasındadır.
<b>02</b>   Ana hat x = 0 boyunca yüzer çatalı geriye çeker. Ortak kol teli R18 makaranın alt yarısını dolaşır. Sabit yönlendirmelerden iki kola girer.
<b>03</b>   Her kolda 13 kılavuz, 12 körük hücresi, tek yay şeridi ve yumuşak bir başlık var. Tel merkezden 22 mm içteki burçlardan geçer.
<b>04</b>   Gövde işaretleri, ön kurtarma parçaları ve elektrikli kontrol donanımı farklı olgunluktadır. Tüketici ürünü için ayrıca koruyucu kılıf ve doğrulanmış kurtarma bağlantısı gerekir.''',
'Patlatılmış görünüm ve montaj filmi ilk B geometrisini kullanır. B2 düzeltmeleri sayfa 8’de.')
page('04   /   MEKANİZMA','Kolun hangi bölgesi bükülür?','IcYapi.png',
'Bir tel, üç farklı moment yanıtı.',
'''Kökten uca dört hücrelik üç bölge için k = 650 / 530 / 440 N·mm/rad ve açılma ön yükü M0 = 0 / 30 / 65 N·mm alındı. Bunlar fiziksel ölçüm bekleyen tasarım hedefleridir.
Serbest hareketin ilk yaklaşımı q = max(0, (22T - M0) / k). T newton, q radyan. Uçta gecikme için gereken eşikler yaklaşık 0 / 1,36 / 2,95 N. Temaslı durumda çevre kuvvetlerinin momentleri de dengeye katılır.
0,3 × 24 mm çelik şerit, 32 mm serbest boyda yaklaşık 338 N·mm/rad sağlar. Kalan farkı kılıf, körük ve ön biçimli yerel yay kuponlarıyla ayarlamak gerekir. Renkli bölgeler CAD’de aynı körük geometrisini kullanır. Hedef k ve M0 henüz üretilmiş sayılmaz.''',
'R02, R05, R11 ve D09. Üst kesitte kök, disk, omurga ve tel aynı eksen sistemindedir.')
page('05   /   KİNEMATİK','Önce sağ kol değiyor','Sarilma.jpg',
'33 denge konumu   /   +40 mm kaçıklık',
'''330 × 300 mm elipste ilk pozitif normal yük sağda 1,50 N, solda 3,25 N ortak tel adımında belirdi. 3 N’da sağ kol 9,08 mm tel alırken sol 15,11 mm aldı.
8 N’da çekiş sağda 30,55 mm, solda 32,71 mm. Ortalaması 31,63 mm. Modelin toplam normal yükleri sırasıyla 0,659 ve 0,429 N. Bu değerler basınç, rahatlık veya sarılmanın yeterince güçlü olduğu hakkında sonuç vermez.
İdeal makara ilişkisi uL + uR = 2s. Bir tarafı kilitlerseniz diğer taraf iki kat hız görebilir. Dal başına 34 mm durdurucu tutarsa tam kilitte merkez en çok 17 mm gitmelidir. Durak temasından sonra eşit paylaşım geçersizdir.''',
'04_Analiz/poses.json ve D15. Açılma, denge konumlarının ters oynatımıdır. Süre ve hız temsilidir.')
page('06   /   GÖVDE UYUMU','27 yerleşimde sınırlar','../04_Analiz/Temas.png',
'7 çift taraflı   /   8 tek taraflı   /   6 temassız   /   6 engelli',
'''260, 330, 420 mm en ile 190, 240, 300 mm derinlik çaprazlandı. Her elips için 0 ve ±40 mm yanal konumlar denendi. En geniş gövde yana kayınca açık durumda yaklaşık 23 mm giriş çakışması doğdu. Bu altı durum dışlandı.
Kılıf yarıçapı 48 mm. 6 mm örnek aralığında yerel yay ve temas enerjisi minimize edildi. 3 mm’ye geçişte örnek strok yaklaşık 0,021 mm değişti. Kuvvetler seçilen dolgu katsayısına duyarlı.
Desteği 35’ten 90 mm’ye almak ve dal sınırını uygulamak ayrı bir taramada, ayna varsayımıyla 21 konumun 12’sinde çift temasa işaret etti. İki konumda çözüm sıçradı. Deneyle karşılaştırılana kadar çalışma alanına alınmamalı.''',
'R24, Temas.md, Mesafe.csv, D15. Gövde modeli sert elipstir. Nüfus kapsaması veya doku modeli değildir.')
page('07   /   TAHRİK','Tork bütçesi dar','Detay-3.png',
'0,240 N·m ideal istek   /   0,300 N·m ayırma hedefi',
'''R15 tamburda 2 × 8 N çekiş 0,240 N·m ister. 31,63 mm / 15 mm = 2,109 rad veya 120,82°. Ana hat 8 mm/s için yaklaşık 5,09 dev/dk, 0,128 W ve 3,95 s gerekir. Enerji hesabı örnek çevrimde 0,235 J giriş işi verdi.
Pololu 4695, MIC-5E ve SK1 1.5 F adayları için kartuşta üretici birleşim ölçüleri doğrulanacak. 86 dev/dk verim noktasını 5 dev/dk sürekli kapasitesi olarak kullanmadık.
Sürtünme duyarlılığında istek 0,323 N·m’ye çıkabilir. Ayırıcı eşiğini yükseltmek yerine sürtünmeyi ve hedef çekişi düşürmek gerekir. İki dalın gerilimi, tambur ve motor konumu bağımsız ölçülmeli.''',
'D02 ve D07. 34 mm’de durum denetimi için kayma, ölçüm hatası ve durma yolu payı ayrılmalı.')
page('08   /   CAD DENETİMİ','İlk montajdan B2’ye','SolidCraft.png',
'İlk sürümde 573 aday çift, yedi bindirme.',
'''Kızak direkleri ±9’dan ±26 mm’ye taşındı. Ray eni 64 mm oldu. Hareketli Ø41 mm makaraya yanal 1,5 mm nominal pay kalıyor. Duvara iki cep açıldı, uç tutamakları yükseltildi, tel kuyruğunun bindirmesi kırpıldı ve arka destekler y = -150 mm’ye taşındı.
SolidCraft montajında tambur dönme ve kızak öteleme ilişkisi 0,261799 mm/°. 50. adımda 120,816° ve 31,6296 mm elde edilir. Katı tel güzergâhı açık konuma aittir. Filmdeki esnek şekil ayrı sayısal çözümden gelir.
Türkişi CAD Agent’ın ölçüm yaklaşımıyla STEP yeniden okundu. 230 katı geçerli. Kaynak hacimden fark -0,278 mm³. Değişen parçalarla ilgili 154 çiftte ve 2 mm aralıkla 18 kızak konumunda bindirme bulunmadı. Esnek tel hareketi bu taramada yoktur.''',
'B1_D10.md, D10_hareket.md, B2_delta.md, B2_sweep.json, solidcraft.json. Hacim malzeme kütlesi değildir.')
page('09   /   ÜRETİM','İlk numune tek hücre','Detay-1.png',
'36 mm adım   /   33–43 mm yarıçap   /   1,3 mm radyal fark',
'''İlk olarak ayrılabilir çekirdekli kısa döküm kuponu ve baskılı TPU karşılaştırması yap. Eğik cidarın normal kalınlığı yaklaşık 0,67 mm’ye iner. Keskin profilin kat diplerini yuvarlamadan ve kalıp çıkışını çözmeden seri kalıp açma.
Düz şeritte düşük sehim, kıvrılmış durumda burulma güveni vermez. D09 büyük dönme riskine işaret ediyor. Yatay testte düşük sürtünmeli düzlemle destekle. Desteğin tepkisini ve ilave sürtünmesini ayrıca ölç. C seçeneğinde düşey eksenli çift çatalı sınamak gerekir.
4 A3 pafta ve 5 DXF kritik parçaları kapsıyor. Tabla ön ve arkasında nominal pay sıfır. M3 sıkma, kılavuz tutulması, şerit bağlantısı, kat radyüsleri ve dikişler üretimden önce kapanmalıdır.''',
'R06, R16–18, R25–26. D09, D11 ve 05_Cizim. Resimler imalat hazırlığı içindir, üretim onayı taşımaz.')
page('10   /   ARIZA VE KAÇIŞ','Bırakma nasıl sınanacak?','C_Birakma.png',
'İlk kural, yük altında çıkış yolu kalması.',
'''Kavrama bobini bırakıldığında tamburun geri sürülebilmesi gerekir. Tam açıkta yay momenti azalır. Sürtünme veya sıkışma geri dönüşü kesebilir. Bilezik, bağımsız kurtarma işlevi görmez.
Uç pimi ve ön bloklar temsilidir. Kök sökülse de sürekli tel yük taşıyabilir. Ayrı C kartuşunda 19 mm pim çekişi sürgüye 49 mm yol açar. Bu, toplam 68 mm’yi karşılamaz. İki uçta bağımsız tahliye, gevşek tel ve kolun kapalı tutulması gerekir. B montajına entegre edilmedi. Yükte serbest bırakma kanıtlanmadı.
Önce izole ve perdeli numunede enerji kaybı, sıkışma, tel kopması, kaynaklı kavrama ve takılı kılıfı sınayın. Ardından iki hat yükü, basınç haritası, artık kuvvet, savrulma ve çıkarma kuvvetini kaydedin. Güç dönüşü hareket başlatmamalı. Bağımsız incelemeden önce insan testi yok.''',
'D03, D12, D13 ve D16. Görsel C kartuşudur. 22 yazılım senaryosu fiziki bırakmayı göstermez. R19 ve ISO/TR 23482-1.')
page('11   /   TESLİM','Prototip bütçesi','Studio_open.png',
'2.476–7.134 USD   /   tek tezgâh prototipi',
'''33 satırdaki mekanik kalemler yaklaşık 1.246–3.419 USD, ek kılıf, bırakma, kontrol ve koruma karşılığı 770–2.395 USD. Kalıp ve ilk montaj 460–1.320 USD. Deney ekipmanıyla toplam 3.376–14.134 USD.
Fiyatların ikisi liste fiyatına, diğerleri mühendislik karşılıklarına dayanıyor. Ürünleşme ve uygunluk bütçesi dahil değil.
<b>İlerleme kararı</b>   Enerjisiz uyum kontrolü, körük kuponu ve bağımsız bırakma numunesi ile devam edilebilir. Tam mekanizma için yük yolunu, mekanik kaçışı, serbest açılmayı, destek ihtiyacını ve tekrarlı çalışmayı kanıtlamak gerekiyor.''',
'D08.md ve BOM.csv. Araştırmaların doğrudan bağlantıları proje ana sayfasında ve 01_Arastirma dizininde.')
page('12   /   KAYNAKLAR','İzlenebilir tasarım','Koruk.png',
'30 araştırma notu   /   68 bağlantı',
'''Bükülme ve eyleme için Yale Grab Lab, Kontoudis ve Gao çalışmalarını karşılaştırdık. Tel yönlendirme ve paylaşım için WO2013185231A1 ile EP3383599A2 incelendi. Sarılma örnekleri ABD, Çin, Japonya ve Güney Kore yayınlarıyla birlikte ele alındı.
Biyomekanik için sarılma araştırmaları, HuggieBot ve Türkiye ile Almanya antropometri yayınları kullanıldı. Ölçü dizileri aynı bireyleri temsil etmiyor.
Kataloglar motor, kavrama ve ayırıcı için bileşen verisi sağlar. Sistemin yükünü veya insan güvenliğini belirlemez. Kaynak notları, deney koşulları ve doğrudan yayın bağlantıları çevrimdışı dizinden açılabilir.''',
'R01–R30. Aynı yayına giden farklı bağlantılar olabilir. Patent taraması örneklemdir.')
links=[('Yale • Odhner','https://www.eng.yale.edu/grablab/pubs/Odhner_IROS2012.pdf'),('Gao • 2021','https://www.frontiersin.org/journals/neurorobotics/articles/10.3389/fnbot.2021.702031/full'),('ETH • HuggieBot','https://ethz.ch/en/news-and-events/eth-news/news/2021/06/robots-for-comfort-and-counsel.html'),('ISO • testler','https://www.iso.org/standard/71564.html'),('Pololu 4695','https://www.pololu.com/product/4695/specs'),('Ogura MIC','https://ogura-clutch.com/files/pdf/MIC.pdf'),('R+W SK1','https://www.rw-couplings.com/product/sk1/')]
def path(img):
    return (r/'05_Cizim' if img.startswith(('Detay','Taban')) else r/'06_Studio')/img
def makepdf():
    W,H=960,660
    c=Canvas(str(out/'SARMAL.pdf'),pagesize=(W,H));c.setTitle('SARMAL  /  B2     •     Manken tezgâhı')
    def txt(x,y,s,size=12,col=ink,font='Book'):
        c.setFillColor(HexColor(col));c.setFont(font,size);c.drawString(x,H-y,s)
    def para(x,y,s,w,sz,ld,col=ink,font='Book'):
        q=Paragraph(s,ParagraphStyle('a',fontName=font,fontSize=sz,textColor=HexColor(col),leading=ld))
        _,h=q.wrap(w,900);q.drawOn(c,x,H-y-h);return y+h
    for i,(cat,title,img,lead,body,src) in enumerate(P):
        c.setFillColor(HexColor(paper));c.rect(0,0,W,H,fill=1,stroke=0)
        txt(36,36,'S A R M A L    /    B2',12,teal,'Heavy');txt(744,36,cat,11,teal,'Heavy')
        c.setStrokeColor(HexColor('#D6D1BF'));c.line(36,H-52,924,H-52)
        txt(35,106,title,44 if not i else 33,ink,'Heavy')
        txt(37,145,lead,17,copper,'Heavy')
        f=path(img);iw,ih=Image.open(f).size
        k=min(490/iw,346/ih)
        c.drawImage(str(f),435+(490-iw*k)/2,H-174-ih*k,width=iw*k,height=ih*k)
        y=174
        for s in body.splitlines():
            y=para(37,y,s,370,13,18.1,ink)+13
        print(i+1,round(y-13),flush=True)
        para(436,541,src,479,10.7,14,muted)
        if i==11:
            for j,(lab,url) in enumerate(links):
                x=440+j%4*119; yy=487+(j//4)*22;txt(x,yy,lab,11,teal,'Heavy');c.linkURL(url,(x,H-yy-3,x+113,H-yy+13))
        c.setStrokeColor(HexColor(teal));c.line(36,49,924,49)
        txt(37,634,'SAYISAL TASARIM     /     İNSAN KULLANIMI İÇİN DOĞRULANMADI',10,copper,'Heavy')
        txt(863,634,'%02d  /  %02d'%(i+1,len(P)),11,teal,'Heavy')
        c.showPage()
    c.save()
if __name__=='__main__':makepdf()
