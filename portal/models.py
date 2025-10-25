from django.db import models


class MinerDownload(models.Model):
    """Track miner downloads for analytics"""
    wallet_address = models.CharField(max_length=256)
    pool_url = models.CharField(max_length=512)
    worker_name = models.CharField(max_length=128, default='worker1')
    download_timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.wallet_address[:10]}... - {self.download_timestamp}"
    
    class Meta:
        ordering = ['-download_timestamp']


class MiningStats(models.Model):
    """Store mining statistics (optional for future enhancement)"""
    wallet_address = models.CharField(max_length=256)
    hashrate = models.FloatField(default=0)
    shares_accepted = models.IntegerField(default=0)
    shares_rejected = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.wallet_address[:10]}... - {self.hashrate} H/s"
    
    class Meta:
        ordering = ['-last_updated']

