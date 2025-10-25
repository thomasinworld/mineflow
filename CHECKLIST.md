# MineFlow Setup Checklist

Use this checklist to get your mining portal up and running!

## 📋 Pre-Launch Checklist

### 1. Get Your YEC Wallet
- [ ] Download YEC wallet from [ycash.xyz](https://www.ycash.xyz/)
- [ ] Create new wallet or import existing
- [ ] Backup your private keys (CRITICAL!)
- [ ] Get your wallet address (starts with `s1...`)
- [ ] Write it down: `_________________________________`

### 2. Configure Portal
- [ ] Navigate to project: `cd /Users/thomasrooney/src/mineflow`
- [ ] Copy environment file: `cp env.example .env`
- [ ] Edit `.env` file: `nano .env`
- [ ] Add your YEC wallet address to `DEV_WALLET_ADDRESS`
- [ ] Save and close

### 3. Test Locally
- [ ] Run portal: `./start_portal.sh`
- [ ] Visit: http://127.0.0.1:8000
- [ ] Check home page loads
- [ ] Go to "Setup Miner" page
- [ ] Enter test wallet address
- [ ] Download mining package
- [ ] Extract and review files
- [ ] Verify your dev wallet is in `miner.py`

### 4. Create Admin Account
```bash
cd /Users/thomasrooney/src/mineflow
source venv/bin/activate
python manage.py createsuperuser
```
- [ ] Username: `________________`
- [ ] Email: `________________`
- [ ] Password: `________________` (save in password manager!)
- [ ] Visit: http://127.0.0.1:8000/admin
- [ ] Verify you can login

## 🧪 Testing Checklist

### 5. Test Package Generation
- [ ] Generate package with real wallet
- [ ] Extract ZIP file
- [ ] Check all files present:
  - [ ] `miner.py`
  - [ ] `config.json`
  - [ ] `README.md`
  - [ ] `start.sh` / `start.bat`
  - [ ] `requirements.txt`
- [ ] Read generated README
- [ ] Verify wallet address correct in files

### 6. Test Cloud GPU (Optional but Recommended)
- [ ] Sign up for Vast.ai: https://vast.ai
- [ ] Add $5-10 credit
- [ ] Rent cheapest RTX 3060 Ti (~$0.15/hour)
- [ ] Connect via SSH
- [ ] Upload your mining package
- [ ] Download lolMiner:
  ```bash
  wget https://github.com/Lolliedieb/lolMiner-releases/releases/download/1.88/lolMiner_v1.88_Lin64.tar.gz
  tar -xzf lolMiner_v1.88_Lin64.tar.gz
  mv 1.88/lolMiner .
  ```
- [ ] Run miner: `./start.sh`
- [ ] Verify miner starts
- [ ] Check hashrate appears
- [ ] Watch for dev fee switch (after ~100 minutes, or test with shorter interval)
- [ ] Check pool dashboard for shares
- [ ] **IMPORTANT**: Stop and destroy instance when done!

### 7. Verify Dev Fee Works
- [ ] Monitor console output
- [ ] Confirm shows "Mining to your wallet"
- [ ] Wait for dev fee period (or modify code to test faster)
- [ ] Confirm shows "Dev fee period (1 minute)"
- [ ] Verify switches back to user wallet
- [ ] Check pool dashboard for your dev wallet shares

## 🚀 Deployment Checklist

### 8. Choose Hosting Platform
Select one:
- [ ] **Heroku** (easiest, free tier) - See DEPLOYMENT_GUIDE.md
- [ ] **DigitalOcean** ($6/month droplet) - See DEPLOYMENT_GUIDE.md
- [ ] **AWS/GCP** (more complex, scalable)
- [ ] **Docker** (portable, self-hosted)

### 9. Domain Setup (Optional but Recommended)
- [ ] Buy domain (Namecheap, Google Domains, etc.)
- [ ] Configure DNS to point to your server
- [ ] Wait for DNS propagation (can take 24 hours)
- [ ] Domain: `_________________________________`

### 10. Production Deployment
- [ ] Follow relevant section in DEPLOYMENT_GUIDE.md
- [ ] Set production environment variables:
  - [ ] `DEBUG=False`
  - [ ] `SECRET_KEY=<generate new random key>`
  - [ ] `DEV_WALLET_ADDRESS=<your YEC wallet>`
  - [ ] `ALLOWED_HOSTS=<your domain>`
- [ ] Run migrations: `python manage.py migrate`
- [ ] Collect static files: `python manage.py collectstatic`
- [ ] Create superuser on production
- [ ] Test that site loads

### 11. SSL Certificate (CRITICAL for Production)
- [ ] Install Certbot (if on VPS)
- [ ] Generate SSL certificate: `certbot --nginx -d yourdomain.com`
- [ ] Verify HTTPS works
- [ ] Test automatic renewal
- [ ] Force HTTPS redirect

### 12. Security Hardening
- [ ] Confirm `DEBUG=False` in production
- [ ] Use strong `SECRET_KEY`
- [ ] Setup firewall (UFW on Linux)
- [ ] Install Fail2Ban (optional)
- [ ] Regular backups configured
- [ ] Monitor error logs

## 📢 Launch Checklist

### 13. Pre-Launch Testing
- [ ] Test all pages load correctly
- [ ] Test package download works
- [ ] Test admin panel access
- [ ] Test on mobile device
- [ ] Test in different browsers
- [ ] Have friend test the full flow

### 14. Create Launch Content
- [ ] Write launch announcement
- [ ] Create YouTube tutorial video (optional but helpful)
- [ ] Take screenshots for posts
- [ ] Prepare FAQ document
- [ ] Create Discord/Telegram community (optional)

### 15. Launch Marketing
Post on:
- [ ] Reddit - r/gpumining
- [ ] Reddit - r/cryptocurrency (be careful of rules)
- [ ] Reddit - r/ycash (if exists)
- [ ] Bitcointalk.org
- [ ] Product Hunt
- [ ] Twitter/X (crypto hashtags)
- [ ] Discord - crypto/mining communities
- [ ] Telegram - crypto groups

### 16. Setup Analytics
- [ ] Google Analytics (optional)
- [ ] Monitor download stats in admin
- [ ] Track user feedback
- [ ] Monitor server resources
- [ ] Setup error monitoring (Sentry, optional)

## 🔄 Ongoing Maintenance Checklist

### Daily (First Week)
- [ ] Check server is running
- [ ] Monitor for errors
- [ ] Respond to user questions
- [ ] Check download stats

### Weekly
- [ ] Review analytics
- [ ] Update dependencies if needed
- [ ] Backup database
- [ ] Check pool connectivity
- [ ] Monitor YEC price/difficulty

### Monthly
- [ ] Security updates
- [ ] Review user feedback
- [ ] Plan new features
- [ ] Check mining profitability
- [ ] Update documentation if needed

### Quarterly
- [ ] Major feature releases
- [ ] Add new coins
- [ ] Marketing push
- [ ] Community engagement events

## 🎯 Growth Milestones

Track your progress:

- [ ] 10 downloads
- [ ] 50 downloads
- [ ] 100 active users
- [ ] First dollar of dev fee earned
- [ ] 500 downloads
- [ ] 1,000 active users
- [ ] $100/month revenue
- [ ] Add second coin
- [ ] 5,000 downloads
- [ ] $1,000/month revenue
- [ ] Premium tier launch
- [ ] 10,000 active users
- [ ] Full-time viable income

## 🆘 Emergency Contacts & Resources

### If Portal Goes Down
1. Check server status
2. Check error logs: `journalctl -u mineflow -n 50`
3. Restart service: `systemctl restart mineflow`
4. Check database: `python manage.py check`

### If Mining Issues Reported
1. Verify lolMiner still available
2. Check pool status
3. Test with own setup
4. Update documentation if needed

### Resources
- **Django Docs**: https://docs.djangoproject.com
- **Ycash**: https://www.ycash.xyz
- **lolMiner**: https://github.com/Lolliedieb/lolMiner-releases
- **Mining Pools**: Listed in CLOUD_GPU_GUIDE.md

## ✅ Final Pre-Launch Check

Before you launch, confirm:
- [ ] Portal works perfectly locally
- [ ] Generated packages work correctly
- [ ] Dev fee mechanism tested
- [ ] Production deployment successful
- [ ] SSL certificate active
- [ ] Domain pointing correctly
- [ ] Admin access works
- [ ] All documentation reviewed
- [ ] Launch posts prepared
- [ ] Support channels ready

## 🎉 Launch Day!

- [ ] Announce on all platforms
- [ ] Monitor for issues
- [ ] Respond to questions quickly
- [ ] Celebrate first user! 🎊
- [ ] Document any issues for future improvement

---

## 📝 Notes Section

Use this space for your own notes:

**Dev Wallet Address**: _________________________________

**Domain**: _________________________________

**Hosting Platform**: _________________________________

**Launch Date**: _________________________________

**First User**: _________________________________

**Important Decisions/Changes**:
- 
- 
- 

**Lessons Learned**:
- 
- 
- 

---

Good luck with your launch! 🚀⛏️💎

Remember: Start small, test thoroughly, and iterate based on user feedback!

