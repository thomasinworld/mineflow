# Cloud GPU Mining Guide

This guide will help you test MineFlow with cloud GPU services. Perfect for users without physical GPUs!

## 💰 Cost Warning

⚠️ **IMPORTANT**: Cloud GPU mining may NOT be profitable!

- Cloud GPU rental: $0.10 - $0.80/hour
- YEC mining profit: Varies based on difficulty and price
- **Calculate profitability BEFORE you start!**

Use this as a **testing/learning tool**, not necessarily for profit.

## 🌐 Recommended Cloud GPU Providers

### 1. Vast.ai (Cheapest)
- **Cost**: $0.10-$0.30/hour for RTX 3060-3090
- **Pros**: Very cheap, pay-per-second billing
- **Cons**: Less reliable, community hosts
- **Best for**: Testing and learning

### 2. RunPod (Best Balance)
- **Cost**: $0.20-$0.40/hour
- **Pros**: Good reliability, easy interface
- **Cons**: Slightly more expensive
- **Best for**: Serious mining tests

### 3. Lambda Labs (Most Reliable)
- **Cost**: $0.50-$1.10/hour
- **Pros**: Enterprise-grade, very reliable
- **Cons**: More expensive
- **Best for**: Production if profitable

## 🚀 Quick Start: Vast.ai

### Step 1: Create Account
1. Go to [vast.ai](https://vast.ai)
2. Sign up and add credit ($5-10 for testing)
3. Verify your account

### Step 2: Find a GPU Instance
1. Click "Search" in the dashboard
2. Filter by:
   - GPU: NVIDIA RTX 3060 Ti or better
   - CUDA: 11.0+
   - Disk Space: At least 10GB
3. Sort by $/hour (lowest first)
4. Look for "Verified" hosts

### Step 3: Rent the Instance
1. Click "Rent" on a suitable machine
2. Select "On-start script" option
3. Use this start script:

```bash
#!/bin/bash
apt-get update
apt-get install -y python3 python3-pip wget unzip
```

4. Click "Create" and wait for instance to start

### Step 4: Connect via SSH
```bash
# Get SSH command from Vast.ai dashboard
ssh -p PORT root@IP_ADDRESS
```

### Step 5: Download and Setup Miner

```bash
# Download your miner package from your MineFlow portal
wget http://your-mineflow-site.com/path/to/mineflow-yec.zip
# Or upload via SCP if downloaded locally

unzip mineflow-yec.zip
cd mineflow-yec

# Download lolMiner
wget https://github.com/Lolliedieb/lolMiner-releases/releases/download/1.88/lolMiner_v1.88_Lin64.tar.gz
tar -xzf lolMiner_v1.88_Lin64.tar.gz
mv 1.88/lolMiner .
chmod +x lolMiner

# Start mining
chmod +x start.sh
./start.sh
```

### Step 6: Monitor Mining
- Watch console output for hashrate
- Check shares accepted/rejected
- Monitor GPU temperature (should be <80°C)
- Watch for dev fee switches (every 100 minutes)

### Step 7: Stop and Destroy Instance
```bash
# Press Ctrl+C to stop mining
exit  # Exit SSH
# Go to Vast.ai dashboard and DESTROY instance (to stop billing!)
```

⚠️ **Don't forget to destroy the instance!** You're billed per second while it's running.

## 🚀 Quick Start: RunPod

### Step 1: Create Account
1. Go to [runpod.io](https://runpod.io)
2. Sign up and add credit
3. Verify email

### Step 2: Deploy GPU Pod
1. Click "Deploy" → "GPU Pods"
2. Select a GPU (RTX 3060 Ti or better)
3. Choose "PyTorch" template (comes with CUDA)
4. Set disk size: 20GB
5. Click "Deploy"

### Step 3: Access the Pod
1. Wait for pod to start
2. Click "Connect" → "SSH over exposed TCP"
3. Copy the SSH command

```bash
ssh root@your-pod-address -p PORT
```

### Step 4: Setup and Mine

```bash
# Download your miner package
wget http://your-mineflow-site.com/path/to/mineflow-yec.zip
unzip mineflow-yec.zip
cd mineflow-yec

# Download lolMiner
wget https://github.com/Lolliedieb/lolMiner-releases/releases/download/1.88/lolMiner_v1.88_Lin64.tar.gz
tar -xzf lolMiner_v1.88_Lin64.tar.gz
mv 1.88/lolMiner .
chmod +x lolMiner

# Start mining
chmod +x start.sh
./start.sh
```

### Step 5: Stop the Pod
- Press Ctrl+C to stop mining
- Go to RunPod dashboard
- Click "Stop" or "Terminate" the pod

## 📊 Profitability Calculation

Before mining, calculate if it's profitable:

### Example Calculation (RTX 3070)

**Income Side:**
- Hashrate: ~60 Sol/s (for YEC)
- Daily YEC mined: ~1.2 YEC (varies with difficulty)
- YEC price: $0.10 (check current price!)
- Daily income: $0.12

**Cost Side:**
- Cloud GPU: $0.25/hour
- Daily cost: $6.00 (24 hours)
- Pool fee (2%): -$0.0024
- Dev fee (1%): -$0.0012

**Profit/Loss:**
- Daily: -$5.88 ❌ **NOT PROFITABLE**

### When Cloud Mining Works:
- YEC price spikes significantly
- You get extremely cheap GPU time (<$0.05/hour)
- You're mining for learning, not profit
- You have free/subsidized cloud credits

## 💡 Tips for Cloud GPU Mining

### 1. Start Small
- Rent for 1-2 hours first
- Test everything works
- Calculate actual profitability
- Then decide if you want to continue

### 2. Monitor Actively
- Check miner output every hour
- Verify shares are being accepted
- Monitor GPU temperature
- Check pool dashboard

### 3. Use Reliable Pools
- Larger pools = more consistent payouts
- Check pool fees (usually 1-2%)
- Verify pool has good uptime

### 4. Set Payout Thresholds
- High threshold = fewer tx fees
- Low threshold = faster access to funds
- Balance based on your mining duration

### 5. Automate Shutdown
You can set up auto-shutdown after X hours:

```bash
#!/bin/bash
# Add to your mining script
(sleep 7200; shutdown now) &  # Shutdown after 2 hours
./start.sh
```

## 🔍 Troubleshooting

### "CUDA driver not found"
```bash
# Install NVIDIA drivers
apt-get update
apt-get install -y nvidia-driver-515
reboot
```

### "No GPU detected"
```bash
# Check GPU
nvidia-smi

# If not working, the instance might not have GPU properly configured
# Destroy and rent a different instance
```

### "Low hashrate"
- Check GPU temperature (might be throttling)
- Try different mining pool
- Verify nothing else is using GPU
- Check if GPU model matches listing

### "Connection refused to pool"
- Verify pool URL is correct
- Try different pool
- Check if pool is down (visit pool website)
- Verify firewall isn't blocking (rare on cloud GPUs)

## 📈 Alternative: Own GPU vs Cloud

### Physical GPU (One-time cost)
- RTX 3060 Ti: ~$300-400 used
- Power cost: $0.10-0.15/day
- Break-even: ~3-6 months at current rates
- You own the hardware

### Cloud GPU (Rental)
- No upfront cost
- Pay only when mining
- Can stop anytime
- No hardware to maintain
- Usually NOT profitable for YEC

## 🎯 Recommendation

**For Testing MineFlow:**
- Use Vast.ai for 1-2 hours: ~$0.20-0.60 total
- Perfect for learning and testing
- See your setup in action

**For Serious Mining:**
- Calculate profitability first
- Consider buying used GPU if profitable
- Cloud mining rarely profitable long-term
- Focus on learning and experimentation

## 📚 Resources

- [WhatToMine Calculator](https://whattomine.com) - Calculate profitability
- [Ycash Explorer](https://explorer.ycash.xyz) - Check your balance
- [lolMiner GitHub](https://github.com/Lolliedieb/lolMiner-releases) - Get latest miner
- [Vast.ai](https://vast.ai) - Cheapest cloud GPUs
- [RunPod](https://runpod.io) - Reliable cloud GPUs

## ⚠️ Final Warning

**Don't mine blind!** Always:
1. Calculate expected profit/loss
2. Start with 1-2 hour test
3. Monitor actual results
4. Decide if it makes sense to continue
5. Remember to STOP/DESTROY instances when done

Happy (responsible) mining! ⛏️

