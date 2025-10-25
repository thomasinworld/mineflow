# MineFlow Quick Start Guide

Get your mining portal running in 5 minutes!

## For Portal Operators

### Step 1: Install Dependencies
```bash
cd /Users/thomasrooney/src/mineflow
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Step 2: Configure Your Dev Wallet
```bash
cp .env.example .env
# Edit .env and add your YEC wallet address
```

### Step 3: Initialize Database
```bash
python manage.py migrate
python manage.py createsuperuser
```

### Step 4: Run the Server
```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000`

## For Miners (Your Users)

### What They Need:
1. **YEC Wallet** - Get one from [ycash.xyz](https://www.ycash.xyz/)
2. **GPU** - NVIDIA GPU with updated drivers
3. **lolMiner** - Download from [GitHub](https://github.com/Lolliedieb/lolMiner-releases/releases)

### Quick Mining Setup:
1. Go to your MineFlow site
2. Click "Setup Miner"
3. Enter wallet address
4. Download package
5. Download lolMiner
6. Run `start.sh` (Linux/Mac) or `start.bat` (Windows)

Done! ✅

## Testing with Cloud GPU

### Vast.ai Quick Test
```bash
# On Vast.ai instance
wget your-mineflow-url/generated-package.zip
unzip mineflow-yec.zip
cd mineflow-yec
wget https://github.com/Lolliedieb/lolMiner-releases/releases/download/latest/lolMiner_linux.tar.gz
tar -xzf lolMiner_linux.tar.gz
chmod +x start.sh
./start.sh
```

## Troubleshooting

### "lolMiner not found"
- Download lolMiner and place in mining folder

### "No GPU detected"  
- Update GPU drivers
- Check GPU compatibility

### "Connection refused"
- Check pool URL
- Try different pool

## Next Steps

- Read full [README.md](README.md) for detailed docs
- Check admin panel for statistics
- Add more coins (contribute!)
- Deploy to production

---

Questions? Open an issue on GitHub!

