# 基础示例 — 返回 Python 版本信息
# 路由: GET /hello
import sys

def handler(request):
    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': {
            'message': 'Hello from EdgeOne Python Functions!',
            'path': request.path,
            'method': request.method,
            'pythonVersion': sys.version,
        }
    }
