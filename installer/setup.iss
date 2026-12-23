[Setup]
AppName=ProxyNet
AppVersion=1.2.5
AppPublisher=Javad2420
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
DefaultDirName={autopf}\ProxyNet
DefaultGroupName=ProxyNet
UninstallDisplayIcon={app}\ProxyNet.exe
Compression=lzma2
SolidCompression=yes
OutputDir=..\release
OutputBaseFilename=ProxyNet-Setup-v1.2.5-Win64
SetupIconFile=..\assets\icon.ico
PrivilegesRequired=admin
CloseApplications=yes

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal\assets\core\plugins"

[Files]
Source: "..\dist\ProxyNet\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\ProxyNet"; Filename: "{app}\ProxyNet.exe"
Name: "{userdesktop}\ProxyNet"; Filename: "{app}\ProxyNet.exe"; Tasks: desktopicon

[Run]
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""sing-tun ({app}\_internal\assets\core\sing-box.exe)"""; Flags: runhidden waituntilterminated; StatusMsg: "Cleaning old firewall rules..."
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet sing-box Inbound"""; Flags: runhidden waituntilterminated; StatusMsg: "Updating Windows Firewall rule..."
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet_KillSwitch_BlockAll"""; Flags: runhidden waituntilterminated; StatusMsg: "Cleaning stale Kill Switch rules..."
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet_KillSwitch_AllowProxy"""; Flags: runhidden waituntilterminated; StatusMsg: "Cleaning stale Kill Switch rules..."
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet_KillSwitch_AllowCore"""; Flags: runhidden waituntilterminated; StatusMsg: "Cleaning stale Kill Switch rules..."
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall add rule name=""ProxyNet sing-box Inbound"" dir=in action=allow program=""{app}\_internal\assets\core\sing-box.exe"" protocol=any profile=any enable=yes"; Flags: runhidden waituntilterminated; StatusMsg: "Allowing ProxyNet core in Windows Firewall..."
Filename: "{app}\ProxyNet.exe"; Description: "{cm:LaunchProgram,ProxyNet}"; Flags: nowait postinstall skipifsilent

[UninstallRun]
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet sing-box Inbound"""; Flags: runhidden; RunOnceId: "RemoveProxyNetFirewallRule"
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""sing-tun ({app}\_internal\assets\core\sing-box.exe)"""; Flags: runhidden; RunOnceId: "RemoveProxyNetLegacyFirewallRule"
Filename: "{sys}\netsh.exe"; Parameters: "advfirewall firewall delete rule name=""ProxyNet_KillSwitch_BlockAll"""; Flags: runhidden; RunOnceId: "RemoveProxyNetKSBlock"
