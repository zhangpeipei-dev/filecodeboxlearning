from apps.base.dependencies import IPRateLimit
from core.settings import settings

ip_limit = {
    "error": IPRateLimit(count=settings.errorCount, minutes=settings.errorMinute),
    "upload": IPRateLimit(count=settings.uploadCount, minutes=settings.uploadMinute),
}