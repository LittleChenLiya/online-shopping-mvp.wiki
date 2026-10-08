"""04 交易与冻结管理：接口级实跑验证（仅标准库；需先启动 05 模块的 server.py）。

用法：python verify_trades.py [端口]
覆盖测试用例 T07（冻结与冻结后拦截）、T08（未冻结成交被拒、冻结后成交下架）、T09（冻结后失败恢复上线）。
退出码 0 表示全部通过。
"""
import json
import sys
import urllib.error
import urllib.request

PORT = sys.argv[1] if len(sys.argv) > 1 else '8011'
BASE = f'http://127.0.0.1:{PORT}'
PNG_1PX = ('data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJ'
           'AAAADUlEQVR42mP8z8DwHwAFAAH/q842iQAAAABJRU5ErkJggg==')
RESULTS = []


class Client:
    """带会话 Cookie 的最小 HTTP 客户端。"""

    def __init__(self):
        self.cookie = ''

    def call(self, method, path, payload=None):
        body = json.dumps(payload).encode('utf-8') if payload is not None else None
        request = urllib.request.Request(BASE + path, data=body, method=method)
        request.add_header('X-Requested-With', 'ShopApp')
        if body is not None:
            request.add_header('Content-Type', 'application/json')
        if self.cookie:
            request.add_header('Cookie', self.cookie)
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                status, text = response.status, response.read().decode('utf-8')
                set_cookie = response.headers.get('Set-Cookie')
                if set_cookie:
                    self.cookie = set_cookie.split(';')[0]
        except urllib.error.HTTPError as error:
            status, text = error.code, error.read().decode('utf-8')
        try:
            return status, json.loads(text)
        except ValueError:
            return status, text


def status_is(status, message=None):
    """生成断言：HTTP 状态码符合预期，可选校验错误文案。"""
    def verify(actual):
        return actual[0] == status and (message is None or actual[1].get('error') == message)
    return verify


def step(no, title, expected, actual, verify):
    ok = bool(verify(actual))
    RESULTS.append(ok)
    body = json.dumps(actual[1], ensure_ascii=False)
    print(f'[{"PASS" if ok else "FAIL"}] {no} {title}')
    print(f'        期望: {expected}')
    print(f'        实际: HTTP {actual[0]} {body[:240]}')
    return actual


def observe(no, title, note, actual, verify):
    """记录当前实现行为，不计入通过率。"""
    body = json.dumps(actual[1], ensure_ascii=False)
    print(f'[观察] {no} {title}')
    print(f'        说明: {note}')
    print(f'        实际: HTTP {actual[0]} {body[:240]}')
    print(f'        判定: {"符合当前实现" if verify(actual) else "与观察点不符"}')
    return actual


def main():
    print(f'服务地址: {BASE}')
    seller, buyer = Client(), Client()

    step('T07-0', '未登录访问卖家交易接口', '401，提示先登录', seller.call('GET', '/api/trades'),
         status_is(401, '请先登录卖家账号'))
    seller.call('POST', '/api/login', {'username': 'seller', 'password': 'seller12345'})
    published = step('前置', '发布在售商品', '200，返回商品 id', seller.call(
        'POST', '/api/products', {'name': '测试相机', 'description': '九成新，功能完好',
                                  'price': '1999.50', 'image': PNG_1PX}), status_is(200))
    product_id = published[1]['id']
    first = step('前置', '买家甲提交意向', '200，返回意向 id', buyer.call(
        'POST', '/api/intents', {'product_id': product_id, 'buyer_name': '买家甲',
                                 'contact': '13800000001', 'note': '希望周末看货'}), status_is(200))
    second = step('前置', '买家乙提交意向', '200，返回意向 id', buyer.call(
        'POST', '/api/intents', {'product_id': product_id, 'buyer_name': '买家乙',
                                 'contact': '13800000002', 'note': ''}), status_is(200))
    step('前置', '卖家查看意向列表', '200，商品 active，意向 2 条且均 pending', seller.call('GET', '/api/trades'),
         lambda r: status_is(200)(r) and r[1]['product']['status'] == 'active'
         and len(r[1]['intents']) == 2
         and {i['status'] for i in r[1]['intents']} == {'pending'})
    step('T08-1', '未冻结直接成交应被拒绝', '409，提示必须先冻结', seller.call(
        'POST', '/api/trade', {'product_id': product_id, 'action': 'success'}),
        status_is(409, '商品必须先选择买家并冻结，才能处理交易结果'))
    step('T07-1', '选择买家乙冻结商品', '200，商品冻结', seller.call(
        'POST', '/api/trade', {'product_id': product_id, 'action': 'freeze',
                               'intent_id': second[1]['id']}), status_is(200))
    step('T07-2', '冻结结果落库', '200，商品 frozen，选中买家乙且其意向为 selected', seller.call('GET', '/api/trades'),
         lambda r: status_is(200)(r) and r[1]['product']['status'] == 'frozen'
         and r[1]['product']['selected_intent_id'] == second[1]['id']
         and {i['id']: i['status'] for i in r[1]['intents']}[second[1]['id']] == 'selected'
         and {i['id']: i['status'] for i in r[1]['intents']}[first[1]['id']] == 'pending')
    step('T07-3', '冻结后新购买意向应被拒绝', '409，商品当前不可购买', buyer.call(
        'POST', '/api/intents', {'product_id': product_id, 'buyer_name': '买家丙',
                                 'contact': '13800000003', 'note': ''}),
        status_is(409, '商品当前不可购买，请刷新页面'))
    step('T09-1', '冻结后记录交易失败', '200，商品恢复上线', seller.call(
        'POST', '/api/trade', {'product_id': product_id, 'action': 'failure'}), status_is(200))
    step('T09-2', '失败后商品恢复在售', '200，买家接口看到 active', buyer.call('GET', '/api/product'),
         lambda r: status_is(200)(r) and r[1]['product']['status'] == 'active')
    step('T09-3', '恢复上线后买家丙可提交意向', '200，可再次联系', buyer.call(
        'POST', '/api/intents', {'product_id': product_id, 'buyer_name': '买家丙',
                                 'contact': '13800000003', 'note': ''}), status_is(200))
    step('T08-2', '改选买家甲并冻结', '200，商品冻结', seller.call(
        'POST', '/api/trade', {'product_id': product_id, 'action': 'freeze',
                               'intent_id': first[1]['id']}), status_is(200))
    step('T08-3', '冻结后成交', '200，商品下架', seller.call(
        'POST', '/api/trade', {'product_id': product_id, 'action': 'success'}), status_is(200))
    step('T08-4', '成交后买家首页下架', '200，product 为 null', buyer.call('GET', '/api/product'),
         lambda r: status_is(200)(r) and r[1]['product'] is None)
    sold_trades = step('T08-5', '成交后意向状态与交易流水', '200，买家甲 completed、其余 closed，流水依次为 success/freeze/failure/freeze',
         seller.call('GET', '/api/trades'),
         lambda r: status_is(200)(r)
         and {i['id']: i['status'] for i in r[1]['intents']}[first[1]['id']] == 'completed'
         and {i['id']: i['status'] for i in r[1]['intents']}[second[1]['id']] == 'closed'
         and [e['action'] for e in r[1]['events']] == ['success', 'freeze', 'failure', 'freeze'])
    observe('T08-5', '成交后 GET /api/trades 的 product 字段',
            'list_trades 只查 status in (active,frozen)，成交后此处为 null，已售记录改由 03 的 GET /api/products 提供',
            sold_trades, lambda r: r[1]['product'] is None)
    step('T05', '成交后已售商品保留在卖家历史', '200，历史首条为 sold 且带 sold_at，可下载',
         seller.call('GET', '/api/products'),
         lambda r: status_is(200)(r) and r[1]['products'][0]['status'] == 'sold'
         and r[1]['products'][0]['sold_at'])
    step('T08-6', '成交后可发布下一件', '200，新商品发布成功', seller.call(
        'POST', '/api/products', {'name': '测试镜头', 'description': '全新未拆封',
                                  'price': '899', 'image': PNG_1PX}), status_is(200))

    print(f'\n结果: {sum(RESULTS)}/{len(RESULTS)} 项通过')
    return 0 if all(RESULTS) else 1


if __name__ == '__main__':
    sys.exit(main())
