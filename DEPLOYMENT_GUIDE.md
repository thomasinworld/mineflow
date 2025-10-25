# MineFlow Deployment Guide

Complete guide for deploying MineFlow portal to production.

## 🎯 Deployment Options

1. **Heroku** - Easiest, free tier available
2. **DigitalOcean** - Good balance of price/performance
3. **AWS/GCP** - Enterprise-grade, more complex
4. **VPS (Linode, Vultr)** - Maximum control
5. **Docker** - Portable across platforms

## 🚀 Option 1: Heroku (Easiest)

### Prerequisites
- Heroku account
- Git installed locally

### Step 1: Install Heroku CLI
```bash
# Mac
brew tap heroku/brew && brew install heroku

# Linux
curl https://cli-assets.heroku.com/install.sh | sh

# Windows
# Download from: https://devcenter.heroku.com/articles/heroku-cli
```

### Step 2: Prepare Your Project

Create `Procfile`:
```bash
web: gunicorn mineflow.wsgi:application --bind 0.0.0.0:$PORT
```

Create `runtime.txt`:
```
python-3.10.12
```

Update `requirements.txt`:
```bash
echo "gunicorn==21.2.0" >> requirements.txt
echo "whitenoise==6.5.0" >> requirements.txt
```

### Step 3: Update Django Settings

Edit `mineflow/settings.py`:

```python
import os
import dj_database_url

# Add whitenoise to middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # Add this
    # ... rest of middleware
]

# Static files
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Security
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
```

### Step 4: Deploy to Heroku

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-mineflow-app

# Set environment variables
heroku config:set DEBUG=False
heroku config:set SECRET_KEY="your-super-secret-key-here"
heroku config:set DEV_WALLET_ADDRESS="your-yec-wallet-address"

# Deploy
git add .
git commit -m "Prepare for Heroku deployment"
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser
```

Your app is now live at: `https://your-mineflow-app.herokuapp.com`

## 🚀 Option 2: DigitalOcean Droplet

### Step 1: Create Droplet
1. Create DigitalOcean account
2. Create new Droplet
   - OS: Ubuntu 22.04 LTS
   - Size: Basic $6/month (sufficient for portal)
   - Add SSH key

### Step 2: Connect and Setup
```bash
ssh root@your-droplet-ip

# Update system
apt update && apt upgrade -y

# Install dependencies
apt install -y python3 python3-pip python3-venv nginx git

# Install PostgreSQL (optional, better than SQLite for production)
apt install -y postgresql postgresql-contrib
```

### Step 3: Setup Application
```bash
# Create application user
adduser mineflow
usermod -aG sudo mineflow
su - mineflow

# Clone your repository
git clone https://github.com/yourusername/mineflow.git
cd mineflow

# Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn psycopg2-binary

# Create .env file
cat > .env << EOF
SECRET_KEY=your-secret-key-here
DEBUG=False
DEV_WALLET_ADDRESS=your-yec-wallet
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
EOF

# Run migrations
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

### Step 4: Setup Gunicorn Service
```bash
sudo nano /etc/systemd/system/mineflow.service
```

Add:
```ini
[Unit]
Description=MineFlow Django Application
After=network.target

[Service]
User=mineflow
Group=www-data
WorkingDirectory=/home/mineflow/mineflow
Environment="PATH=/home/mineflow/mineflow/venv/bin"
ExecStart=/home/mineflow/mineflow/venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/home/mineflow/mineflow/mineflow.sock \
          mineflow.wsgi:application

[Install]
WantedBy=multi-user.target
```

Start service:
```bash
sudo systemctl start mineflow
sudo systemctl enable mineflow
sudo systemctl status mineflow
```

### Step 5: Setup Nginx
```bash
sudo nano /etc/nginx/sites-available/mineflow
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /home/mineflow/mineflow;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/home/mineflow/mineflow/mineflow.sock;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/mineflow /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

### Step 6: Setup SSL with Let's Encrypt
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

Your site is now live at: `https://your-domain.com`

## 🐳 Option 3: Docker Deployment

### Step 1: Create Dockerfile
```dockerfile
FROM python:3.10-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy project
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput

# Run migrations
RUN python manage.py migrate

EXPOSE 8000

CMD ["gunicorn", "mineflow.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
```

### Step 2: Create docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    command: gunicorn mineflow.wsgi:application --bind 0.0.0.0:8000
    volumes:
      - .:/app
      - static_volume:/app/staticfiles
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      - db
  
  db:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=mineflow
      - POSTGRES_USER=mineflow
      - POSTGRES_PASSWORD=your-db-password
  
  nginx:
    image: nginx:alpine
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf
      - static_volume:/app/staticfiles
    ports:
      - "80:80"
    depends_on:
      - web

volumes:
  postgres_data:
  static_volume:
```

### Step 3: Build and Run
```bash
# Build
docker-compose build

# Run
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

## 🔒 Production Security Checklist

### 1. Django Settings
- [ ] Set `DEBUG=False`
- [ ] Set strong `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Enable HTTPS redirects
- [ ] Set secure cookie flags
- [ ] Configure CORS if needed

### 2. Server Security
- [ ] Setup firewall (UFW)
- [ ] Install Fail2Ban
- [ ] Keep system updated
- [ ] Use strong SSH keys
- [ ] Disable root SSH login
- [ ] Setup automatic security updates

### 3. Application Security
- [ ] Regular dependency updates
- [ ] Setup error monitoring (Sentry)
- [ ] Configure logging
- [ ] Regular database backups
- [ ] Rate limiting (Django Ratelimit)
- [ ] Input validation

### 4. SSL/TLS
- [ ] Install SSL certificate
- [ ] Force HTTPS
- [ ] Setup auto-renewal
- [ ] Use strong cipher suites
- [ ] Enable HSTS

## 📊 Monitoring

### Setup Basic Monitoring
```bash
# Install monitoring tools
pip install django-health-check

# Add to INSTALLED_APPS
INSTALLED_APPS += ['health_check']

# Add to urls.py
path('health/', include('health_check.urls')),
```

### Log Rotation
```bash
sudo nano /etc/logrotate.d/mineflow
```

Add:
```
/var/log/mineflow/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 mineflow www-data
    sharedscripts
}
```

## 🔄 Continuous Deployment

### GitHub Actions (Example)
Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.HOST }}
          username: ${{ secrets.USERNAME }}
          key: ${{ secrets.SSH_KEY }}
          script: |
            cd /home/mineflow/mineflow
            git pull
            source venv/bin/activate
            pip install -r requirements.txt
            python manage.py migrate
            python manage.py collectstatic --noinput
            sudo systemctl restart mineflow
```

## 💰 Cost Estimates

### Heroku
- Free tier: Limited hours/month
- Hobby: $7/month
- Production: $25+/month

### DigitalOcean
- Basic Droplet: $6/month
- With managed database: $15/month
- With CDN: +$5/month

### AWS/GCP
- Variable, $10-50+/month
- More complex setup
- Better for high traffic

## 🆘 Troubleshooting

### "Bad Gateway" Error
```bash
# Check Gunicorn status
sudo systemctl status mineflow

# Check Gunicorn logs
sudo journalctl -u mineflow -n 50

# Restart services
sudo systemctl restart mineflow
sudo systemctl restart nginx
```

### Static Files Not Loading
```bash
# Recollect static files
python manage.py collectstatic --noinput

# Check permissions
sudo chown -R mineflow:www-data /home/mineflow/mineflow/staticfiles
```

### Database Connection Errors
```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check database exists
sudo -u postgres psql -l
```

## 📚 Additional Resources

- [Django Deployment Checklist](https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/)
- [Gunicorn Deployment](https://docs.gunicorn.org/en/stable/deploy.html)
- [Nginx Configuration](https://nginx.org/en/docs/)
- [Let's Encrypt](https://letsencrypt.org/)

Happy deploying! 🚀

