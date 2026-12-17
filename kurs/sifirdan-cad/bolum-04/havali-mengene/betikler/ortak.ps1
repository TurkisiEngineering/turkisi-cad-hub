# Havalı mengene ortak başlık. Kilit ALINDIKTAN sonra dot-source edilir.
$arac = 'C:\Claude SolidWorks Örnekleri\_araçlar'
$cizik = '<calisma-klasoru>'
$klasor = '<proje-klasoru>'
$sablon = 'C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\Harezmind Parça.PRTDOT'
$sablonAsm = 'C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\Harezmind Montaj.ASMDOT'
if (-not ('Sw' -as [type])) { Add-Type -Path "$arac\SwCom.cs" }
$hlMetin = [IO.File]::ReadAllText("$arac\SwHelpers.ps1") -replace "(?m)^Add-Type -Path [^\r\n]*SwCom\.cs'", ''
$eskiEAP = $ErrorActionPreference; $ErrorActionPreference = 'SilentlyContinue'
. ([ScriptBlock]::Create($hlMetin))
$ErrorActionPreference = $eskiEAP
Wait-SW 5
$swDir = 'C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS'
[Reflection.Assembly]::LoadFrom("$swDir\SolidWorks.Interop.sldworks.dll") | Out-Null
[Reflection.Assembly]::LoadFrom("$swDir\api\redist\SolidWorks.Interop.swconst.dll") | Out-Null
[Reflection.Assembly]::LoadFrom("$swDir\api\redist\SolidWorks.Interop.swmotionstudy.dll") | Out-Null
if (-not ('MB' -as [type])) {
    Add-Type -Path "$cizik\MB.cs" -ReferencedAssemblies @("$swDir\SolidWorks.Interop.sldworks.dll", "$swDir\api\redist\SolidWorks.Interop.swconst.dll", "$swDir\api\redist\SolidWorks.Interop.swmotionstudy.dll")
}
$app = $script:app
$mb = New-Object MB -ArgumentList (, $app)
[Sw]::Call($app, 'SetUserPreferenceToggle', 10, $false) | Out-Null   # ölçü giriş penceresi kapalı

function Kaydet-Parca($doc, [string]$yol) {
    $sonuc = [Sw]::SaveChecked($doc, $yol, $false)
    Write-Host "  $sonuc"
    if (-not $sonuc.StartsWith('KAYIT TAMAM')) { throw "kayıt başarısız: $sonuc" }
}
function Ozellik($doc, [string]$ad, [string]$deger) {
    $ext = [Sw]::Get($doc, 'Extension')
    $cpm = [System.__ComObject].InvokeMember('CustomPropertyManager', [Reflection.BindingFlags]::GetProperty, $null, $ext, @(''))
    [Sw]::Call($cpm, 'Add3', $ad, 30, $deger, 2) | Out-Null
}
function Malzeme($doc, [string]$ad) {
    [Sw]::Call($doc, 'SetMaterialPropertyName2', '', 'SOLIDWORKS Materials', $ad) | Out-Null
    Write-Host ("  malzeme: " + [Sw]::Get($doc, 'MaterialIdName'))
}
function Acik-Belgeler { $l = @(); $b = [Sw]::Call($app, 'GetFirstDocument'); while ($b) { $l += [string][Sw]::Call($b, 'GetTitle'); $b = [Sw]::Call($b, 'GetNext') }; return , $l }
