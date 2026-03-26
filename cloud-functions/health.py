# 健康检查
# 路由: GET /health
from datetime import datetime, timezone

def handler(request):
    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': {
            'status': 'okll',
            'timestamp': datetime.now(timezone.utc).isoformat(),
        }
    }
