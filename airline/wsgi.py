import os
import sys

from django.core.wsgi import get_wsgi_application

# 添加虚拟环境路径
sys.path.append('/var/www/airline/env')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'airline..settings')

application = get_wsgi_application()
