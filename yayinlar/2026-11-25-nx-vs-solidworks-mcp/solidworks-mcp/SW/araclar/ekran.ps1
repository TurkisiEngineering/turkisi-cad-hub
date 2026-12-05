# SolidWorks ana penceresinin (unsur ağacı dahil) ekran görüntüsünü alır.
# Kullanım: & 'C:\Claude SolidWorks Örnekleri\_araçlar\ekran.ps1' 'çıktı.png'
# PrintWindow kullanır: SolidWorks öne gelmese de (odak kısıtlaması) yalnızca kendi penceresi yakalanır.
# Not: MainWindowHandle bazen bir bildirim balonunu gösterir; bu yüzden başlığı "SOLIDWORKS" ile başlayan pencere aranır.
param([string]$out)
Add-Type @'
using System; using System.Text; using System.Runtime.InteropServices;
public static class SwWin2 {
 public delegate bool EnumProc(IntPtr h, IntPtr l);
 [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p, IntPtr l);
 [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
 [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern bool IsIconic(IntPtr h);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint f);
 public struct RECT { public int L, T, R, B; }
 public static IntPtr Find(uint pid) {
  IntPtr found = IntPtr.Zero;
  EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p); if (p != pid || !IsWindowVisible(h)) return true;
   var sb = new StringBuilder(512); GetWindowText(h, sb, 512); if (sb.ToString().StartsWith("SOLIDWORKS")) { found = h; return false; } return true; }, IntPtr.Zero);
  return found; } }
'@
Add-Type -AssemblyName System.Drawing
$h = [SwWin2]::Find([uint32](Get-Process SLDWORKS | Select-Object -First 1).Id)
if ($h -eq [IntPtr]::Zero) { throw 'SOLIDWORKS ana penceresi bulunamadi' }
if ([SwWin2]::IsIconic($h)) { [void][SwWin2]::ShowWindow($h, 9) }
[void][SwWin2]::SetForegroundWindow($h); Start-Sleep -Milliseconds 1000
$r = New-Object SwWin2+RECT; [void][SwWin2]::GetWindowRect($h, [ref]$r)
$bmp = New-Object Drawing.Bitmap ($r.R - $r.L), ($r.B - $r.T); $g = [Drawing.Graphics]::FromImage($bmp)
$hdc = $g.GetHdc(); $ok = [SwWin2]::PrintWindow($h, $hdc, 2); $g.ReleaseHdc($hdc); if (-not $ok) { throw "PrintWindow basarisiz" }; $bmp.Save($out, [Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose()
"Kaydedildi: $out"
