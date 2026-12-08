/**
 * FilmNoir · 请求侧解除条件缓存(Stash 版,署名 your98k)
 *
 * 背景:RevenueCat SDK 用自定义头 x-revenuecat-etag / x-rc-last-refresh-time
 * 发起条件请求,服务端直接回 304 Not Modified、不带 body。
 * 304 没有响应体,response 脚本拿不到任何内容,所以权益永远改不了。
 * 本脚本在请求发出前删掉这两个头,让服务端返回 200 + 完整 customer info,
 * 后面的响应脚本才有东西可改。
 *
 * 只对命中 bundle 的 FilmNoir 请求生效,其他 App 原样放行。
 */
(function () {
  var DROP = {
    'x-revenuecat-etag': 1,
    'x-rc-last-refresh-time': 1,
    'if-none-match': 1,
    'if-modified-since': 1,
  };

  function trim(s) {
    return String(s === undefined || s === null ? '' : s).replace(/^\s+|\s+$/g, '');
  }

  function headerValue(headers, name) {
    if (!headers) return '';
    var lower = name.toLowerCase();
    for (var k in headers) {
      if (!Object.prototype.hasOwnProperty.call(headers, k)) continue;
      if (k.toLowerCase() === lower) {
        var v = headers[k];
        return Array.isArray(v) ? String(v[0] || '') : String(v === undefined || v === null ? '' : v);
      }
    }
    return '';
  }

  var cfg = {
    enable: true,
    bundle: 'app.filmnoir.appstore',
    ua: 'FilmNoir/',
    verbose: false,
  };
  try {
    var raw = typeof $argument === 'undefined' ? '' : $argument;
    if (raw && typeof raw === 'string' && trim(raw).charAt(0) === '{') {
      var o = JSON.parse(raw);
      if (o.enable === false || o.enable === 'false') cfg.enable = false;
      if (o.bundle) cfg.bundle = trim(o.bundle);
      if (o.ua) cfg.ua = trim(o.ua);
      if (o.verbose === true || o.verbose === 'true') cfg.verbose = true;
    }
  } catch (e) {
    /* 参数坏了就用默认值,不影响放行 */
  }

  if (!cfg.enable) {
    $done({});
    return;
  }

  var req = typeof $request !== 'undefined' && $request ? $request : {};
  var headers = req.headers || {};
  var bundle = trim(headerValue(headers, 'x-client-bundle-id')).toLowerCase();
  var ua = trim(headerValue(headers, 'user-agent'));

  var matched;
  if (bundle) {
    matched = bundle === cfg.bundle.toLowerCase();
  } else {
    matched = ua.length > 0 && ua.toLowerCase().indexOf(cfg.ua.toLowerCase()) === 0;
  }

  if (!matched) {
    $done({});
    return;
  }

  var out = {};
  var dropped = [];
  for (var k in headers) {
    if (!Object.prototype.hasOwnProperty.call(headers, k)) continue;
    if (DROP[k.toLowerCase()]) {
      dropped.push(k);
      continue;
    }
    out[k] = headers[k];
  }

  if (cfg.verbose) {
    try {
      console.log('filmnoir-req: dropped=' + (dropped.join(',') || '-') + ' url=' + String(req.url || '').slice(0, 80));
    } catch (e) {
      /* 日志失败不影响主流程 */
    }
  }

  $done({ headers: out });
})();
