// 黄豆短剧 Surge 版（由 lxtx 原脚本改 Surge 语法：$request 入口、http-request、$done response）
var SERVER = 'https://lxtx.us.ci/hdvip-ios';

var req = $request;
var rawHeaders = req.headers || {};
var headers = {};
Object.keys(rawHeaders).forEach(function (k) { headers[k.toLowerCase()] = rawHeaders[k]; });
var body = req.body || '';
var url = req.url;
var siteHost = headers['x-site-host'] || headers.host || '';
var rid = headers['requestid'] || headers['request-id'] || headers['x-request-id'] || '';

var fwd = {
  'Content-Type': 'application/octet-stream',
  'requestid': rid,
  'x-site-host': siteHost,
  'x-pass-token': '@Lxdr91'
};
['version', 'devicetype', 'devicekind', 'sessionid', 'time', 'sign', 'devicebrand', 'devicemodel', 'systemversion'].forEach(function (k) {
  if (headers[k]) fwd[k] = headers[k];
});

var target = SERVER + url.replace(/^https?:\/\/[^/]+\/api/, '');

$httpClient.post({
  url: target,
  headers: fwd,
  body: body,
  timeout: 15
}, function (err, resp, data) {
  if (err) {
    $done({ response: { status: 500, headers: { 'Content-Type': 'application/octet-stream' }, body: '' } });
    return;
  }
  $done({ response: { status: (resp && resp.status) || 200, headers: (resp && resp.headers) || {}, body: data } });
});
