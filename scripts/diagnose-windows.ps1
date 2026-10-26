# Diagnóstico não destrutivo. Não instala, altera serviços ou lê credenciais.
# Execute no PowerShell: .\scripts\diagnose-windows.ps1
# Para verificar pastas conhecidas: -ProjectPaths 'C:\caminho\CraftBridge','C:\caminho\Hyperframe'
param([string[]]$ProjectPaths = @())
$ErrorActionPreference = 'Stop'
$os = Get-CimInstance Win32_OperatingSystem
$cpu = Get-CimInstance Win32_Processor
$gpu = Get-CimInstance Win32_VideoController
$disk = Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=3'
$tools = foreach ($tool in @('git','node','python','py','codex','ffmpeg','blender')) {
    $command = Get-Command $tool -ErrorAction SilentlyContinue
    $version = $null
    if ($command -and $tool -in @('git','node','python','py','codex')) {
        try { $version = (& $tool --version 2>&1 | Out-String).Trim() }
        catch { $version = 'Versão não obtida' }
    }
    [PSCustomObject]@{ Name=$tool; Available=[bool]$command; Version=$version }
}
$projects = foreach ($path in $ProjectPaths) {
    [PSCustomObject]@{ RequestedPath=$path; Exists=(Test-Path -LiteralPath $path -PathType Container) }
}
[PSCustomObject]@{
    OS=$os.Caption; Version=$os.Version; Build=$os.BuildNumber
    RAM_GB=[math]::Round($os.TotalVisibleMemorySize / 1MB,2)
    CPU=@($cpu | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors)
    GPU=@($gpu | Select-Object Name,DriverVersion)
    Disks=@($disk | Select-Object DeviceID,@{n='FreeGB';e={[math]::Round($_.FreeSpace / 1GB,2)}},@{n='TotalGB';e={[math]::Round($_.Size / 1GB,2)}})
    Tools=@($tools); Projects=@($projects)
    Limitations='Não verifica suporte de segurança do Windows, atualizações pendentes, VRAM confiável, compatibilidade GPU, APIs CraftBridge, contas ou integrações.'
} | ConvertTo-Json -Depth 6
