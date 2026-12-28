const lib={
 "body": {
  "title": "Görev gövdesi",
  "num": "01",
  "clip": "01_govde",
  "page": 2,
  "info": "Şasi yükleri askı kulaklarından yan kirişlere aktarır. Üst panelin altındaki aviyonik kasetler servis için ayrılabilir.",
  "note": "Yüksek kazançlı antenin azimut ve yükseliş eksenlerini ayrı sürün. Gövde kapaklarının ayrılması teknik videoda gösterilir.",
  "test": "J_HGA_AZ +10°   ·   J_HGA_EL +9°",
  "joints": 2,
  "closed": 215,
  "links": 0
 },
 "mobility": {
  "title": "Rocker-bogie",
  "num": "02",
  "clip": "02_rocker",
  "page": 3,
  "info": "Sol ve sağ rocker, pinyonlu diferansiyelle ters yönde döner. İki bogie arka dört tekerin yük paylaşımına katılır.",
  "note": "Bu belge tahrik çıkışlarını içerir. Petekler ayrı belgededir. Hareket videosunda iki sistem birlikte gösterilir.",
  "test": "J_LIFT +10 mm   ·   J_D_PIN -7°   ·   J_L +7°   ·   J_B_L -3°   ·   J_STL0 +2°   ·   J_R -7°",
  "joints": 16,
  "closed": 205,
  "links": 2
 },
 "wheels": {
  "title": "Petek tekerler",
  "num": "03",
  "clip": "03_petek",
  "page": 4,
  "info": "Altı bağımsız teker. Her birinde iki nikel titanyum ağ levhası ve değiştirilebilir dış kuşak bulunur.",
  "note": "Video, sonlu eleman çözümünde hesaplanan küçük deformasyonu büyüterek gösterir. SolidCraft mafsalları rijit döner.",
  "test": "J_WL0 +10°   ·   J_WL1 +11°   ·   J_WL2 +12°   ·   J_WR0 +13°   ·   J_WR1 +14°   ·   J_WR2 +15°",
  "joints": 6,
  "closed": 276,
  "links": 0
 },
 "mast": {
  "title": "Keşif direği",
  "num": "04",
  "clip": "04_direk",
  "page": 5,
  "info": "Katlama mili, yatay tarama ve başlık eğimi. Stereo kameralar ile lazer tarayıcı aynı başlıkta yer alır.",
  "note": "Bağımsız belge görev konumunda açılır. İniş kademesiyle taşınırken katlama açısı −90° olmalıdır.",
  "test": "J_MAST -45°   ·   J_PAN +8°   ·   J_TILT +10°",
  "joints": 3,
  "closed": 100,
  "links": 0
 },
 "arm": {
  "title": "Numune kolu",
  "num": "05",
  "clip": "05_kol",
  "page": 6,
  "info": "Beş dönel eklem, iki ana kol ve uç takımı. Ölçülen açılar katlanmış konuma göre tanımlıdır.",
  "note": "Kılavuz köprüsü karot geçişini kapatır. Filmdeki manyetik toz tutunması varsayımsaldır.",
  "test": "J_A1 -8°   ·   J_A2 +10°   ·   J_A3 +8°   ·   J_A4 -5°   ·   J_A5 +30°",
  "joints": 5,
  "closed": 139,
  "links": 0
 },
 "drone": {
  "title": "Öncü hava aracı",
  "num": "06",
  "clip": "06_drone",
  "page": 7,
  "info": "Taş kalkanı, iniş ayakları ve iki karşı dönüşlü rotor. Dört pala, iki kumanda tablası ve altı itici birlikte hareket eder.",
  "note": "Göbek hareketi için J_R1A ve J_ROT1 kullanılır. Tam indirme için önce kalkan serbest bırakılmalı ve gezici ilerlemelidir.",
  "test": "J_UAV +10 mm   ·   J_SHIELD +90 mm   ·   J_ROT1 +32°   ·   J_R1S +0,2793 mm   ·   J_R1T +32°   ·   J_R1P0 +0,2793 mm   ·   J_R1P1 +0,2793 mm   ·   J_R1P2 +0,2793 mm   ·   J_R1A +2°   ·   J_R1B +2°   ·   J_ROT2 -32°   ·   J_R2S +0,2793 mm   ·   J_R2T -32°   ·   J_R2P0 +0,2793 mm   ·   J_R2P1 +0,2793 mm   ·   J_R2P2 +0,2793 mm   ·   J_R2A +2°   ·   J_R2B +2°",
  "joints": 18,
  "closed": 211,
  "links": 14
 },
 "sky": {
  "title": "Sky Crane",
  "num": "07",
  "clip": "07_sky",
  "page": 8,
  "info": "Sekiz itki arayüzü ve üç tambur. Düşey ayrım, 75 mm etkin tambur yarıçapıyla sarım açısına bağlanır.",
  "note": "Sabit referans alt askı uçlarıdır. SolidCraft halatlarını başlangıç boyunda gösterir. Video açılan boyu canlandırır.",
  "test": "J_SKY +620 mm   ·   J_DR0 +473,6451°   ·   J_DR1 +473,6451°   ·   J_DR2 +473,6451°",
  "joints": 4,
  "closed": 196,
  "links": 3
 }
}