[Setup]
AppName=Lorem PDF
AppVersion=1.0
DefaultDirName={pf}\LoremPDF
DefaultGroupName=Lorem PDF
OutputDir=dist_installer
OutputBaseFilename=LoremPDF_Setup
Compression=lzma
SolidCompression=yes
SetupIconFile=logo.ico

[Files]
Source: "dist\main.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Lorem PDF"; Filename: "{app}\main.exe"
Name: "{group}\Uninstall Lorem PDF"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\main.exe"; Description: "Launch Lorem PDF"; Flags: nowait postinstall skipifsilent