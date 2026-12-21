// 黄豆短剧 Surge 版（http-request 只改 URL+请求头，加密 body 原样透传，不碰 body）
// 站端 POST https://<线路域名>/api/xxx → 改写到作者服务器，服务器解密→会员代取→改写→重加密返回

var SERVER = 'https://lxtx.us.ci/hdvip-ios';
var req = $request;
var headers = {};
Object.keys(req.headers || {}).forEach(function (k) { headers[k.toLowerCase()] = req.headers[k]; });

var siteHost = headers['x-site-host'] || headers.host || '';
var rid = headers['requestid'] || headers['request-id'] || headers['x-request-id'] || '';
headers['x-site-host'] = siteHost;
headers['x-pass-token'] = '@Lxdr91';
headers['requestid'] = rid;
delete headers['host'];
delete headers['content-length'];

var target = SERVER + req.url.replace(/^https?:\/\/[^/]+\/api/, '');

// 不指定 body → Surge 保留原始加密 body 字节透传
$done({ url: target, headers: headers });
