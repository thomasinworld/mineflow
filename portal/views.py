from django.shortcuts import render, redirect
from django.http import HttpResponse, FileResponse
from django.conf import settings
from django.views.decorators.http import require_http_methods
from .models import MinerDownload
import os
import zipfile
from io import BytesIO


def home(request):
    """Home page with setup instructions"""
    context = {
        'dev_fee': '1%',
        'supported_coins': ['YEC (Ycash)'],
    }
    return render(request, 'portal/home.html', context)


def setup(request):
    """Setup page where users configure their miner"""
    return render(request, 'portal/setup.html')


@require_http_methods(["POST"])
def generate_miner(request):
    """Generate customized miner package for download"""
    wallet_address = request.POST.get('wallet_address', '').strip()
    pool_url = request.POST.get('pool_url', 'stratum+tcp://yec.skypool.org:3388').strip()
    worker_name = request.POST.get('worker_name', 'worker1').strip()
    
    if not wallet_address:
        return render(request, 'portal/setup.html', {
            'error': 'Wallet address is required'
        })
    
    # Save download record
    MinerDownload.objects.create(
        wallet_address=wallet_address,
        pool_url=pool_url,
        worker_name=worker_name,
        ip_address=get_client_ip(request)
    )
    
    # Generate miner package
    zip_buffer = create_miner_package(wallet_address, pool_url, worker_name)
    
    response = HttpResponse(zip_buffer.getvalue(), content_type='application/zip')
    response['Content-Disposition'] = 'attachment; filename="mineflow-yec.zip"'
    return response


def create_miner_package(wallet_address, pool_url, worker_name):
    """Create a ZIP package with configured miner"""
    zip_buffer = BytesIO()
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        # Add miner script
        miner_script = generate_miner_script(wallet_address, pool_url, worker_name)
        zip_file.writestr('miner.py', miner_script)
        
        # Add config file
        config = generate_config(wallet_address, pool_url, worker_name)
        zip_file.writestr('config.json', config)
        
        # Add requirements
        requirements = "requests==2.31.0\npsutil==5.9.6\npython-dotenv==1.0.0\n"
        zip_file.writestr('requirements.txt', requirements)
        
        # Add README
        readme = generate_readme(wallet_address, worker_name)
        zip_file.writestr('README.md', readme)
        
        # Add start script for easy execution
        start_script = """#!/bin/bash
# MineFlow YEC Miner Start Script

echo "Starting MineFlow YEC Miner..."
echo "================================"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8+ and try again"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt --quiet

# Start mining
echo "Starting miner..."
python3 miner.py

deactivate
"""
        zip_file.writestr('start.sh', start_script)
        
        # Add Windows start script
        start_bat = """@echo off
echo Starting MineFlow YEC Miner...
echo ================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python 3 is not installed
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\\Scripts\\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt --quiet

REM Start mining
echo Starting miner...
python miner.py

deactivate
pause
"""
        zip_file.writestr('start.bat', start_bat)
    
    return zip_buffer


def generate_miner_script(wallet_address, pool_url, worker_name):
    """Generate the main miner Python script"""
    dev_wallet = settings.DEV_WALLET_ADDRESS
    
    script = f'''#!/usr/bin/env python3
"""
MineFlow - GPU Mining Made Easy
YEC (Ycash) Miner with 1% Dev Fee
"""

import subprocess
import time
import sys
import os
import json
import random
import platform
import urllib.request
import tarfile
import zipfile
from datetime import datetime, timedelta

# Configuration
USER_WALLET = "{wallet_address}"
DEV_WALLET = "{dev_wallet}"
POOL_URL = "{pool_url}"
WORKER_NAME = "{worker_name}"
DEV_FEE_PERCENT = 1.0  # 1% dev fee

# Mining software settings (using lolMiner for YEC/Equihash)
MINER_EXECUTABLE = "lolMiner"  # Will be auto-downloaded if not found
LOLMINER_VERSION = "1.88"  # Latest stable version
LOLMINER_BASE_URL = "https://github.com/Lolliedieb/lolMiner-releases/releases/download"


class MineFlow:
    def __init__(self):
        self.total_time = 0
        self.dev_time = 0
        self.user_time = 0
        self.current_wallet = USER_WALLET
        self.dev_fee_interval = 100  # Switch to dev wallet every 100 minutes
        self.dev_fee_duration = 1    # Mine for dev for 1 minute (1% of 100)
        self.next_dev_switch = time.time() + (self.dev_fee_interval * 60)
        
    def get_mining_command(self, wallet):
        """Generate mining command for lolMiner"""
        # lolMiner command for YEC (Equihash 192,7)
        cmd = [
            MINER_EXECUTABLE,
            "--algo", "EQUI192_7",
            "--pool", POOL_URL,
            "--user", f"{{wallet}}.{{WORKER_NAME}}",
            "--apiport", "0"  # Disable API for simplicity
        ]
        return cmd
    
    def check_miner_available(self):
        """Check if mining software is available"""
        # Check current directory first
        if os.path.exists("./lolMiner") or os.path.exists("./lolMiner.exe"):
            return True
            
        # Check if in PATH
        try:
            subprocess.run([MINER_EXECUTABLE, "--help"], 
                          capture_output=True, 
                          timeout=5)
            return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return False
    
    def download_lolminer(self):
        """Automatically download and install lolMiner"""
        system = platform.system().lower()
        
        print("🔧 lolMiner not found. Downloading automatically...")
        print("=" * 60)
        
        # Determine download URL based on OS
        if system == "linux":
            filename = f"lolMiner_v{{LOLMINER_VERSION}}_Lin64.tar.gz"
            miner_path = f"{{LOLMINER_VERSION}}/lolMiner"
        elif system == "darwin":  # macOS
            # Note: lolMiner doesn't have native macOS builds, use Linux version
            print("⚠️  Note: Using Linux version (may require Rosetta on Apple Silicon)")
            filename = f"lolMiner_v{{LOLMINER_VERSION}}_Lin64.tar.gz"
            miner_path = f"{{LOLMINER_VERSION}}/lolMiner"
        elif system == "windows":
            filename = f"lolMiner_v{{LOLMINER_VERSION}}_Win64.zip"
            miner_path = f"{{LOLMINER_VERSION}}/lolMiner.exe"
        else:
            print(f"❌ Unsupported operating system: {{system}}")
            return False
        
        download_url = f"{{LOLMINER_BASE_URL}}/{{LOLMINER_VERSION}}/{{filename}}"
        
        print(f"📥 Downloading from: {{download_url}}")
        print("This may take a minute...")
        
        try:
            # Download the file
            urllib.request.urlretrieve(download_url, filename)
            print(f"✅ Downloaded {{filename}}")
            
            # Extract the file
            print("📦 Extracting...")
            if filename.endswith('.tar.gz'):
                with tarfile.open(filename, 'r:gz') as tar:
                    tar.extractall()
            elif filename.endswith('.zip'):
                with zipfile.ZipFile(filename, 'r') as zip_ref:
                    zip_ref.extractall()
            
            print("✅ Extracted successfully")
            
            # Move lolMiner to current directory
            if os.path.exists(miner_path):
                target = "./lolMiner.exe" if system == "windows" else "./lolMiner"
                
                # Copy the file
                import shutil
                shutil.copy2(miner_path, target)
                
                # Make executable on Unix systems
                if system in ["linux", "darwin"]:
                    os.chmod(target, 0o755)
                
                print(f"✅ Installed lolMiner to {{target}}")
                
                # Clean up
                os.remove(filename)
                shutil.rmtree(LOLMINER_VERSION)
                print("✅ Cleaned up temporary files")
                
                return True
            else:
                print(f"❌ Could not find {{miner_path}} in extracted files")
                return False
                
        except Exception as e:
            print(f"❌ Error downloading lolMiner: {{e}}")
            print("\\nPlease download manually from:")
            print("https://github.com/Lolliedieb/lolMiner-releases/releases")
            return False
    
    def run(self):
        """Main mining loop"""
        print("=" * 60)
        print("MineFlow - YEC (Ycash) Miner")
        print("=" * 60)
        print(f"Your Wallet: {{USER_WALLET[:20]}}...")
        print(f"Pool: {{POOL_URL}}")
        print(f"Worker: {{WORKER_NAME}}")
        print(f"Dev Fee: {{DEV_FEE_PERCENT}}%")
        print("=" * 60)
        
        # Check if miner is available, download if not
        if not self.check_miner_available():
            print()
            if not self.download_lolminer():
                print()
                print("❌ Failed to auto-download lolMiner")
                print()
                print("Please download manually from:")
                print("https://github.com/Lolliedieb/lolMiner-releases/releases")
                print()
                print("Extract the lolMiner executable to this directory")
                print()
                sys.exit(1)
            print()
            print("✅ lolMiner installed successfully!")
            print()
        
        print("\\nStarting mining operations...\\n")
        
        while True:
            try:
                # Determine which wallet to use
                current_time = time.time()
                
                if current_time >= self.next_dev_switch:
                    # Switch to dev wallet
                    self.current_wallet = DEV_WALLET
                    mining_duration = self.dev_fee_duration * 60
                    print(f"\\n[{{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}}] Dev fee period (1 minute)\\n")
                    self.next_dev_switch = current_time + (self.dev_fee_interval * 60) + mining_duration
                else:
                    # Use user wallet
                    self.current_wallet = USER_WALLET
                    time_until_dev = self.next_dev_switch - current_time
                    mining_duration = min(time_until_dev, 600)  # Max 10 minutes at a time
                    print(f"\\n[{{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}}] Mining to your wallet\\n")
                
                # Start mining process
                cmd = self.get_mining_command(self.current_wallet)
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    universal_newlines=True,
                    bufsize=1
                )
                
                # Monitor mining process
                start_time = time.time()
                while True:
                    # Check if it's time to switch
                    if time.time() - start_time >= mining_duration:
                        process.terminate()
                        try:
                            process.wait(timeout=10)
                        except subprocess.TimeoutExpired:
                            process.kill()
                        break
                    
                    # Read and display miner output
                    line = process.stdout.readline()
                    if line:
                        print(line.rstrip())
                    
                    # Check if process ended
                    if process.poll() is not None:
                        break
                    
                    time.sleep(0.1)
                
                # Update stats
                elapsed = time.time() - start_time
                if self.current_wallet == DEV_WALLET:
                    self.dev_time += elapsed
                else:
                    self.user_time += elapsed
                self.total_time += elapsed
                
            except KeyboardInterrupt:
                print("\\n\\nStopping miner...")
                if 'process' in locals():
                    process.terminate()
                    process.wait()
                break
            except Exception as e:
                print(f"\\nError: {{e}}")
                print("Restarting in 30 seconds...")
                time.sleep(30)
        
        # Print final stats
        print("\\n" + "=" * 60)
        print("Mining Session Complete")
        print("=" * 60)
        print(f"Total time: {{self.total_time / 3600:.2f}} hours")
        print(f"Your mining time: {{self.user_time / 3600:.2f}} hours ({{(self.user_time/self.total_time*100) if self.total_time > 0 else 0:.1f}}%)")
        print(f"Dev fee time: {{self.dev_time / 3600:.2f}} hours ({{(self.dev_time/self.total_time*100) if self.total_time > 0 else 0:.1f}}%)")
        print("=" * 60)


if __name__ == "__main__":
    miner = MineFlow()
    miner.run()
'''
    return script


def generate_config(wallet_address, pool_url, worker_name):
    """Generate config.json file"""
    config = {
        "wallet_address": wallet_address,
        "pool_url": pool_url,
        "worker_name": worker_name,
        "dev_fee_percent": 1.0,
        "coin": "YEC"
    }
    return json.dumps(config, indent=2)


def generate_readme(wallet_address, worker_name):
    """Generate README.md file"""
    readme = f"""# MineFlow - YEC (Ycash) Miner

Thank you for using MineFlow! This package contains everything you need to start mining YEC (Ycash) with your GPU.

## Your Configuration

- **Wallet Address**: {wallet_address}
- **Worker Name**: {worker_name}
- **Dev Fee**: 1% (transparent and fair)

## Quick Start

### Prerequisites

1. **Python 3.8+** - [Download here](https://www.python.org/downloads/)
2. **NVIDIA GPU** with updated drivers
3. **lolMiner** - Download from [GitHub](https://github.com/Lolliedieb/lolMiner-releases/releases)

### Installation Steps

1. **Download lolMiner**:
   - Go to: https://github.com/Lolliedieb/lolMiner-releases/releases
   - Download the latest release for your OS
   - Extract the `lolMiner` executable to this directory

2. **Run the Start Script**:

   **On Linux/Mac**:
   ```bash
   chmod +x start.sh
   ./start.sh
   ```

   **On Windows**:
   ```
   Double-click start.bat
   ```

That's it! The miner will start automatically.

## How It Works

MineFlow is a wrapper around lolMiner that makes GPU mining extremely easy. Here's what it does:

1. **Automatic Setup**: Handles all configuration automatically
2. **Dev Fee Implementation**: Transparently mines 1% of the time to the developer's wallet
3. **Auto-Restart**: Automatically restarts if the miner crashes
4. **Simple Configuration**: No complex config files to edit

## Dev Fee Transparency

This miner includes a 1% developer fee. This means:
- 99 minutes of every 100 minutes mines to YOUR wallet
- 1 minute of every 100 minutes mines to the developer's wallet
- This is clearly displayed in the console output
- The fee supports continued development and support

## Mining Pools

You're currently configured to mine to: {wallet_address}

You can change your pool by editing the `config.json` file or regenerating your miner package.

Popular YEC Pools:
- skypool.org
- 2miners.com
- leafpool.com

## Troubleshooting

### "lolMiner not found"
Make sure you've downloaded lolMiner and placed the executable in this directory.

### "No GPU detected"
Ensure your NVIDIA drivers are up to date.

### Low hashrate
- Check your GPU temperature
- Ensure nothing else is using the GPU
- Update your GPU drivers

## Support

For issues and questions:
- GitHub: [Your GitHub URL]
- Email: [Your Email]

## Cloud GPU Mining

This miner works great on cloud GPU services like:
- Vast.ai
- RunPod
- Lambda Labs
- Google Cloud GPU instances

## License

This software is provided as-is with a 1% dev fee. The dev fee is transparent and necessary for continued development.

Happy Mining! 🚀
"""
    return readme


def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def stats(request):
    """Display mining statistics"""
    downloads = MinerDownload.objects.all()[:50]
    total_downloads = MinerDownload.objects.count()
    
    context = {
        'downloads': downloads,
        'total_downloads': total_downloads,
    }
    return render(request, 'portal/stats.html', context)

