# MineFlow - GPU Mining Made Easy

MineFlow is a web-based GPU mining wrapper that makes cryptocurrency mining accessible to everyone. With a transparent 1% dev fee, MineFlow provides an easy-to-use interface for setting up and managing GPU mining operations.

## 🚀 Features

- **Super Easy Setup**: Enter your wallet address, download, and start mining
- **Transparent Dev Fee**: 1% dev fee clearly disclosed and implemented
- **Auto-Restart**: Automatically restarts mining if it crashes
- **Cloud GPU Ready**: Perfect for Vast.ai, RunPod, Lambda Labs, and other cloud GPU services
- **Modern Web Interface**: Beautiful Django-based portal for configuration and downloads
- **Pre-Configured Packages**: Download ready-to-run mining packages with your wallet pre-configured

## 💎 Supported Coins

Currently supported:
- **YEC (Ycash)** - ASIC-resistant, GPU-friendly

More coins coming soon!

## 📋 Requirements

### For the Web Portal
- Python 3.8+
- Django 4.2+
- SQLite (included with Python)

### For Mining
- NVIDIA GPU with updated drivers
- lolMiner (free download from [GitHub](https://github.com/Lolliedieb/lolMiner-releases/releases))
- Python 3.8+

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd mineflow
```

### 2. Set Up Python Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and set your dev wallet address:
```
DEV_WALLET_ADDRESS=s1YourYcashWalletAddress
```

### 4. Initialize Database

```bash
python manage.py migrate
python manage.py createsuperuser  # Create admin account
```

### 5. Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser!

## 🎯 Usage

### For End Users (Miners)

1. Visit the MineFlow website
2. Click "Setup Miner"
3. Enter your YEC wallet address
4. Select a mining pool (or use the default)
5. Download your customized mining package
6. Download lolMiner from the official source
7. Extract lolMiner to your mining folder
8. Run the start script:
   - **Linux/Mac**: `./start.sh`
   - **Windows**: Double-click `start.bat`

### For Administrators

Access the admin panel at `http://127.0.0.1:8000/admin` to:
- View download statistics
- Monitor mining stats (future feature)
- Manage users and configurations

## 💰 Dev Fee Implementation

The dev fee is implemented transparently:
- **99% of mining time** mines to the user's wallet
- **1% of mining time** mines to the developer's wallet
- The switch happens every 100 minutes (1 minute for dev, 99 for user)
- Console output clearly shows when dev fee mining is active

Example console output:
```
[2025-10-25 14:30:00] Mining to your wallet
... 99 minutes of mining ...
[2025-10-25 16:09:00] Dev fee period (1 minute)
... 1 minute of mining ...
[2025-10-25 16:10:00] Mining to your wallet
```

## 🌐 Deployment

### Deploy to Production

1. **Set environment variables**:
   ```bash
   export DEBUG=False
   export SECRET_KEY="your-production-secret-key"
   export DEV_WALLET_ADDRESS="your-yec-wallet"
   export ALLOWED_HOSTS="yourdomain.com,www.yourdomain.com"
   ```

2. **Collect static files**:
   ```bash
   python manage.py collectstatic
   ```

3. **Use a production server** (e.g., Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn mineflow.wsgi:application --bind 0.0.0.0:8000
   ```

4. **Set up reverse proxy** (Nginx recommended)

### Deploy with Docker (Optional)

Create a `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python manage.py migrate
RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "mineflow.wsgi:application", "--bind", "0.0.0.0:8000"]
```

Build and run:
```bash
docker build -t mineflow .
docker run -p 8000:8000 -e DEV_WALLET_ADDRESS=your-wallet mineflow
```

## 🧪 Testing with Cloud GPUs

MineFlow works great with cloud GPU services:

### Vast.ai
1. Rent a GPU instance with PyTorch or CUDA template
2. Upload your miner package
3. Install lolMiner
4. Run the start script

### RunPod
1. Create a GPU pod
2. Use SSH or web terminal
3. Upload and run your miner

### Google Cloud / AWS
1. Create a GPU instance (e.g., T4, V100)
2. Install CUDA drivers
3. Upload and run your miner

**Cost Note**: Make sure to calculate profitability! Cloud GPU costs can exceed mining profits for some coins.

## 📊 Profitability Considerations

Before mining, consider:
- **Electricity costs** (for physical GPUs)
- **Cloud GPU rental costs** (for cloud mining)
- **Current coin prices** and mining difficulty
- **Pool fees** (usually 1-2%)
- **Dev fee** (1% for MineFlow)

Use profitability calculators:
- [WhatToMine](https://whattomine.com)
- [CoinWarz](https://www.coinwarz.com/mining/gpu)

## 🔒 Security Considerations

- Never share your wallet private keys
- Only download lolMiner from official sources
- Keep your dev wallet address secret (in `.env`)
- Use HTTPS in production
- Regularly update dependencies
- Monitor your miner for unusual behavior

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Add support for more coins (ETH, RVN, ERGO, etc.)
- Add real-time mining statistics dashboard
- Add mobile app
- Add mining pool health monitoring
- Add profit calculator

## 📝 License

This project is provided as-is with a 1% transparent dev fee. The dev fee is necessary for continued development and support.

## ⚠️ Disclaimer

- Mining cryptocurrency involves risk
- Past performance doesn't guarantee future returns
- You are responsible for complying with local laws and regulations
- This software is provided "as-is" without warranty
- Cloud GPU mining may not be profitable - always calculate costs first

## 🆘 Support

For issues and questions:
- Open an issue on GitHub
- Email: your-email@example.com
- Discord: [Your Discord Server]

## 🙏 Acknowledgments

- lolMiner developers for their excellent mining software
- Django community for the web framework
- Ycash community for the coin

## 📈 Roadmap

- [x] YEC (Ycash) support
- [ ] Add more coins (ETH, RVN, ERGO)
- [ ] Real-time mining dashboard
- [ ] Mining statistics API
- [ ] Mobile app
- [ ] Docker compose setup
- [ ] Kubernetes deployment guide
- [ ] Profit calculator integration
- [ ] Pool health monitoring
- [ ] Email notifications for errors

---

**Happy Mining!** ⛏️💎

If you find this useful, consider leaving a star ⭐ on GitHub!

