# 请求回显（echo）— 返回请求的完整信息，支持任意 HTTP 方法
# 路由: ANY /echo
import json

def handler(request):
    # 收集 headers
    headers = dict(request.headers) if hasattr(request.headers, 'items') else {}

    # 收集 query params
    query_params = dict(request.args) if hasattr(request, 'args') else {}

    # 读取 body
    body = ''
    try:
        body = request.get_data()
        if isinstance(body, bytes):
            body = body.decode('utf-8')
    except Exception:
        pass

    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': {
            'method': request.method,
            'path': request.path,
            'queryParams': query_params,
            'headers': headers,
            'body': body,
        }
    }
