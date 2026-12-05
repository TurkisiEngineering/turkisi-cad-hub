# SolidWorks kilidi: aynı anda yalnız TEK süreç SolidWorks'e COM çağrısı yapsın (iki oturum/ajan aynı anda çağırınca SW çöktü, 2026-11-22).
# Kilit KOMUT düzeyindedir: SolidWorks'e dokunan her betik çalışırken alınır, betik biterken bırakılır.
# Okurken, düşünürken, not yazarken kilit TUTULMAZ.
#
# Kullanım:
#   . 'C:\Claude SolidWorks Örnekleri\_araçlar\sw-kilit.ps1'
#   Al-Kilit 'çiz:112-01-102' 5        # sahip adı, tahmini süre (dk). Kilit boşalana kadar bekler.
#   try { ...SolidWorks işi... } finally { Birak-Kilit }
#
# - Oluşturma atomiktir (FileMode.CreateNew); iki süreç aynı anda alamaz.
# - Bayat kilit: dosyadaki PID artık yaşamıyorsa (süreç öldürüldü/çöktü) kilit silinip yeniden denenir.
# - Kilit sahibinin belgelerine dokunma: başkasının açık belgesini kapatma, kaydetme, değiştirme; CloseAllDocuments YASAK.
$script:KilitYol = 'C:\Claude SolidWorks Örnekleri\_araçlar\SW_KILIT.txt'
$script:KilitSahip = $null

$script:SonYol = 'C:\Claude SolidWorks Örnekleri\_araçlar\SW_KILIT_son.txt'
function Al-Kilit([string]$sahip, [int]$tahminiDk = 5, [int]$beklemeDk = 90) {
    $t0 = Get-Date; $yazildi = $false
    # ADALET: kilidi az önce BU süreç bıraktıysa 8 sn geri çekil, bekleyenler (2 sn'de bir yokluyor) girsin.
    try {
        $son = [IO.File]::ReadAllText($script:SonYol)
        if ($son -match "PID:\s*$PID\b" -and $son -match 'Zaman:\s*(\d+)') {
            $gecen = ((Get-Date).ToUniversalTime().Ticks - [long]$Matches[1]) / 1e7
            if ($gecen -lt 8) { Start-Sleep -Milliseconds ([int]((8 - $gecen) * 1000)) }
        }
    } catch {}
    while ($true) {
        try {
            $fs = [IO.File]::Open($script:KilitYol, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write, [IO.FileShare]::None)
            $metin = "Sahip: $sahip`r`nPID: $PID`r`nBaşlangıç: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')`r`nTahmini bitiş: $((Get-Date).AddMinutes($tahminiDk).ToString('HH:mm'))`r`n"
            $b = [Text.UTF8Encoding]::new($false).GetBytes($metin)
            $fs.Write($b, 0, $b.Length); $fs.Close()
            $script:KilitSahip = $sahip
            return
        } catch [System.IO.IOException] {
            $icerik = ''
            try { $icerik = [IO.File]::ReadAllText($script:KilitYol) } catch {}
            if ($icerik -match 'PID:\s*(\d+)') {
                if (-not (Get-Process -Id ([int]$Matches[1]) -ErrorAction SilentlyContinue)) {
                    try { Remove-Item -LiteralPath $script:KilitYol -Force -ErrorAction Stop; continue } catch {}
                }
            }
            if (-not $yazildi) { Write-Host "SW kilidi dolu, bekleniyor: $($icerik -replace "`r`n", ' | ')"; $yazildi = $true }
            if (((Get-Date) - $t0).TotalMinutes -gt $beklemeDk) { throw "SW kilidi $beklemeDk dk içinde alınamadı: $icerik" }
            Start-Sleep -Seconds 2
        }
    }
}

# Kilidi DEVRAL: kilit sahibi süreç donmuşsa ve onu (veya SolidWorks'ü) öldüreceksen ÖNCE bunu çağır.
# Dosyanın üzerine kendi sahip/PID bilgini yazar; böylece öldürme anında kilit boş kalmaz ve bekleyen biri araya giremez
# (2026-11-22: donmuş sahibi öldürünce kilit 500 ms boş kaldı, bekleyen ajan kilidi alıp donmuş SolidWorks'e çağrı yaptı).
function Devral-Kilit([string]$sahip, [int]$tahminiDk = 5) {
    $metin = "Sahip: $sahip`r`nPID: $PID`r`nBaşlangıç: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')`r`nTahmini bitiş: $((Get-Date).AddMinutes($tahminiDk).ToString('HH:mm'))`r`nDevralındı: önceki sahip donmuştu`r`n"
    $b = [Text.UTF8Encoding]::new($false).GetBytes($metin)
    $fs = [IO.File]::Open($script:KilitYol, [IO.FileMode]::OpenOrCreate, [IO.FileAccess]::Write, [IO.FileShare]::None)
    $fs.SetLength(0); $fs.Write($b, 0, $b.Length); $fs.Close()
    $script:KilitSahip = $sahip
}

# SolidWorks'ü yalnız ÇALIŞMIYORSA başlatır ve ROT'ta görünene kadar bekler. Kilit sendeyken çağır (iki örnek açılmasın:
# [Sw]::App() ROT'taki ilk örneği alır, iki örnek olursa taraflar yanlış örneğe bağlanır). SwCom.cs yüklü olmalı.
function Baslat-SW([int]$beklemeDk = 5) {
    if (Get-Process SLDWORKS -ErrorAction SilentlyContinue) { return }
    Start-Process 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\SLDWORKS.exe' | Out-Null
    $t0 = Get-Date; $app = $null
    while (-not $app -and ((Get-Date) - $t0).TotalMinutes -lt $beklemeDk) { Start-Sleep 5; try { $app = [Sw]::App() } catch {} }
    if (-not $app) { throw "SolidWorks $beklemeDk dk içinde ROT'a gelmedi" }
    Start-Sleep 10
}

function Birak-Kilit {
    if (-not $script:KilitSahip) { return }
    try {
        $icerik = [IO.File]::ReadAllText($script:KilitYol)
        if ($icerik -match ('Sahip: ' + [regex]::Escape($script:KilitSahip)) -and $icerik -match "PID:\s*$PID\b") {
            Remove-Item -LiteralPath $script:KilitYol -Force
            try { [IO.File]::WriteAllText($script:SonYol, "PID: $PID`r`nZaman: $((Get-Date).ToUniversalTime().Ticks)`r`n") } catch {}
        }
    } catch {}
    $script:KilitSahip = $null
}
