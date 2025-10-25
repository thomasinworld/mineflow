from django.contrib import admin
from .models import MinerDownload, MiningStats


@admin.register(MinerDownload)
class MinerDownloadAdmin(admin.ModelAdmin):
    list_display = ('wallet_address', 'worker_name', 'download_timestamp', 'ip_address')
    list_filter = ('download_timestamp',)
    search_fields = ('wallet_address', 'worker_name')
    readonly_fields = ('download_timestamp',)


@admin.register(MiningStats)
class MiningStatsAdmin(admin.ModelAdmin):
    list_display = ('wallet_address', 'hashrate', 'shares_accepted', 'shares_rejected', 'last_updated')
    list_filter = ('last_updated',)
    search_fields = ('wallet_address',)
    readonly_fields = ('last_updated',)

