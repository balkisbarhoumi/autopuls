Set-Location $PSScriptRoot
docker compose up -d
Start-Sleep -Seconds 10

Start-Process powershell -WorkingDirectory "$PSScriptRoot\backend" -ArgumentList '-NoExit', '-Command', '.\mvnw.cmd spring-boot:run'
Start-Process powershell -WorkingDirectory "$PSScriptRoot\frontend" -ArgumentList '-NoExit', '-Command', 'npm.cmd start'
Start-Process powershell -WorkingDirectory $PSScriptRoot -ArgumentList '-NoExit', '-Command', 'py ia\predire.py'
Start-Process powershell -WorkingDirectory $PSScriptRoot -ArgumentList '-NoExit', '-Command', 'py simulateur\voitures.py'

Start-Sleep -Seconds 25
Start-Process http://localhost:4200
