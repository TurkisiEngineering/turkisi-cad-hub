# ANA PARAMETRELER

`parameters.list`, son `.sc` dosyası: 91 kullanıcı parametresi. Çapı değiştirme denemesi: `PARAMETRE_TESTI.md`.

| ad | ifade | değer | birim | kaç yerde kullanılıyor |
|---|---|---|---|---|
| `workpiece_diameter` | `40 mm` | 40 | mm | 25 |
| `workpiece_height` | `20 mm` | 20 | mm | 7 |
| `workpiece_bore` | `20 mm` | 20 | mm | 8 |
| `bush_id` | `14 mm` | 14 | mm | 3 |
| `bush_length` | `20 mm` | 20 | mm | 2 |
| `station_count` | `6` | 6 |  | 7 |
| `table_pitch_diameter` | `200 mm` | 200 | mm | 2 |
| `main_shaft_rpm` | `30` | 30 |  | 0 |
| `geneva_center_distance` | `100 mm` | 100 | mm | 3 |
| `geneva_roller` | `16 mm` | 16 | mm | 3 |
| `transfer_angle` | `90 deg` | 90 | deg | 2 |
| `transfer_distance` | `160 mm` | 160 | mm | 1 |
| `lift_height` | `50 mm` | 50 | mm | 10 |
| `gripper_stroke` | `5 mm` | 5 | mm | 1 |
| `press_stroke` | `35 mm` | 35 | mm | 2 |
| `cam_base_radius` | `56 mm` | 56 | mm | 1 |
| `follower_diameter` | `24 mm` | 24 | mm | 10 |
| `follower_arm` | `60 mm` | 60 | mm | 24 |
| `shaft_diameter` | `30 mm` | 30 | mm | 54 |
| `pivot_diameter` | `20 mm` | 20 | mm | 22 |
| `frame_thickness` | `18 mm` | 18 | mm | 15 |
| `mechanical_clearance` | `0.1 mm` | 0,1 | mm | 4 |
| `cam_y` | `100 mm` | 100 | mm | 64 |
| `cam_z` | `150 mm` | 150 | mm | 70 |
| `piv_y` | `180 mm` | 180 | mm | 34 |
| `piv_zu` | `205 mm` | 205 | mm | 34 |
| `piv_zl` | `95 mm` | 95 | mm | 16 |
| `front_y` | `-230 mm` | -230 | mm | 19 |
| `toggle_L` | `55 mm` | 55 | mm | 4 |
| `toggle_end` | `3 deg` | 3 | deg | 2 |
| `platen_stroke` | `32 mm` | 32 | mm | 5 |
| `eject_lift` | `39.5 mm` | 39,5 | mm | 8 |
| `eject_push` | `62 mm` | 62 | mm | 2 |
| `bush_stroke` | `45 mm` | 45 | mm | 5 |
| `mag_stroke` | `65 mm` | 65 | mm | 8 |
| `z_part` | `380 mm` | 380 | mm | 13 |
| `z_deck` | `300 mm` | 300 | mm | 7 |
| `helical_d` | `45.2548 mm` | 45,2548 | mm | 1 |
| `faz` | `0.137 deg` | 0,137 | deg | 2 |
| `Rp` | `table_pitch_diameter/2` | 100 | mm | 22 |
| `robot_R` | `transfer_distance/2/sin(transfer_angle/2)` | 113,1371 | mm | 35 |
| `robot_x` | `Rp+robot_R` | 213,1371 | mm | 82 |
| `dik_y` | `cam_y-helical_d` | 54,7452 | mm | 9 |
| `dik_x` | `sqrt(geneva_center_distance^2-dik_y^2)` | 83,6837 | mm | 8 |
| `dik_aci` | `atan2(dik_y,dik_x)` | 33,1924 | deg | 2 |
| `pim_R` | `geneva_center_distance*sin(180 deg/station_count)` | 50 | mm | 2 |
| `z_top` | `z_part+workpiece_height` | 400 | mm | 0 |
| `rf` | `follower_diameter/2` | 12 | mm | 10 |
| `R0` | `cam_base_radius+rf` | 68 | mm | 11 |
| `cqy` | `piv_y-cam_y` | 80 | mm | 11 |
| `cqzu` | `piv_zu-cam_z` | 55 | mm | 9 |
| `cqzl` | `piv_zl-cam_z` | -55 | mm | 2 |
| `qd` | `sqrt(cqy^2+cqzu^2)` | 97,0824 | mm | 3 |
| `chi_u` | `180 deg+atan2(cqzu,cqy)-acos((qd^2+follower_arm^2-R0^2)/(2*qd*follower_arm))` | 170,6558 | deg | 15 |
| `chi_l` | `180 deg+atan2(cqzl,cqy)+acos((qd^2+follower_arm^2-R0^2)/(2*qd*follower_arm))` | 189,3442 | deg | 3 |
| `cark_R` | `geneva_center_distance*cos(180 deg/station_count)` | 86,6025 | mm | 3 |
| `kilit_R` | `pim_R-geneva_roller/2-4.1 mm` | 37,9 | mm | 2 |
| `yarik_w` | `geneva_roller+mechanical_clearance` | 16,1 | mm | 2 |
| `pim_aci` | `dik_aci+240 deg+faz` | 273,3294 | deg | 0 |
| `nest_d` | `workpiece_diameter+10 mm` | 50 | mm | 10 |
| `tabla_D` | `table_pitch_diameter+workpiece_diameter+30 mm` | 270 | mm | 1 |
| `pinyon_r` | `24 mm` | 24 | mm | 5 |
| `grip_act` | `gripper_stroke*8/5` | 8 | mm | 1 |
| `amp_lift` | `2*asin(lift_height/2/piv_y)` | 15,9671 | deg | 8 |
| `amp_grip` | `asin((grip_act-lift_height/2)/piv_y)+asin(lift_height/2/piv_y)` | 2,5642 | deg | 1 |
| `rack_s` | `pinyon_r*pi*transfer_angle/(180 deg)` | 37,6991 | mm | 1 |
| `amp_sw` | `2*asin(rack_s/2/(140 mm))` | 15,4756 | deg | 6 |
| `amp_pl` | `2*asin(platen_stroke/2/piv_y)` | 10,1994 | deg | 4 |
| `amp_ej` | `2*asin(eject_lift/2/(piv_y+Rp*sin(60 deg)))` | 8,4968 | deg | 4 |
| `amp_bu` | `2*asin(bush_stroke/2/(434 mm-piv_zu))` | 11,2772 | deg | 5 |
| `amp_pr` | `16.972573 deg` | 16,9726 | deg | 1 |
| `s_mag` | `55 mm*mag_stroke/(294.5 mm)` | 12,1392 | mm | 1 |
| `s_ep` | `55 mm*eject_push/(326 mm)` | 10,4601 | mm | 1 |
| `chi_bu` | `180 deg+atan2(cqzu,cqy)-acos((qd^2+follower_arm^2-(R0+11 mm)^2)/(2*qd*follower_arm))` | 160,1226 | deg | 3 |
| `pr_ztop` | `z_part+workpiece_height+125 mm+2*toggle_L*cos(toggle_end)` | 634,8492 | mm | 5 |
| `pr_a0` | `acos((2*toggle_L*cos(toggle_end)-press_stroke)/(2*toggle_L))` | 47,1214 | deg | 2 |
| `kn_y` | `-toggle_L*sin(pr_a0)` | -40,3038 | mm | 8 |
| `kn_z` | `pr_ztop-toggle_L*cos(pr_a0)` | 597,4246 | mm | 8 |
| `pr_tip` | `z_part+workpiece_height+press_stroke` | 435 | mm | 6 |
| `u_y` | `186.184482 mm` | 186,1845 | mm | 5 |
| `u_z` | `586.011228 mm` | 586,0112 | mm | 5 |
| `h_y` | `263.674152 mm` | 263,6742 | mm | 6 |
| `h_z` | `510.543679 mm` | 510,5437 | mm | 7 |
| `p1_y` | `264.069353 mm` | 264,0694 | mm | 14 |
| `p1_z` | `217.543679 mm` | 217,5437 | mm | 7 |
| `can_y` | `205 mm` | 205 | mm | 4 |
| `can_z` | `498 mm` | 498 | mm | 4 |
| `amp_mg` | `2*asin(mag_stroke/2/(294.5 mm))` | 12,6717 | deg | 8 |
| `amp_ep` | `2*asin(eject_push/2/(326 mm))` | 10,9132 | deg | 7 |
| `bush_pilot_length` | `5 mm` | 5 | mm | 3 |
| `roller_pin_d` | `12 mm` | 12 | mm | 22 |

## Sınırlar

- Yalnız `workpiece_diameter` değiştirilerek denendi (40 → 45 → 40). Öbür parametreler okunup listelendi, değişince modelin bozulmayacağı denenmedi.
- Pres kollarının sekiz konum değeri `hesap/kinematik.py` dosyasından gelen sayılardır. `press_stroke` ya da kol boyu değişirse bu dosya yeniden çalıştırılıp değerler elle girilmelidir.
- Kam profilleri denklem eğrisidir (`sketch.equation_curve`). Strok, kol boyu, makara ve temel daire yarıçapı ifadeyle bağlıdır. Olayların başlangıç ve bitiş açıları ile pres genliği `amp_pr` ise sayı olarak yazılıdır; zamanlama parametreden değişmez. Strok parametreleri değiştirilerek denenmedi.
