/**
 * 浮现 Floaty · 请求侧解除条件缓存(Stash 版,署名 your98k)
 *
 * RevenueCat SDK 用 X-RevenueCat-ETag / X-RC-Last-Refresh-Time 发起条件请求,
 * 服务端命中就回 304 —— 304 没有响应体,响应脚本拿不到任何内容,权益永远改不了。
 * 这里只删缓存协商头,不碰 Authorization / Cookie / 其余业务头。
 */
(function () {
  var H = $request.headers || {};
  var DROP = {
    'x-revenuecat-etag': 1,
    'x-rc-last-refresh-time': 1,
    'if-none-match': 1,
    'if-modified-since': 1
  };
  var hit = [];
  for (var k in H) {
    if (!Object.prototype.hasOwnProperty.call(H, k)) continue;
    if (DROP[String(k).toLowerCase()]) {
      delete H[k];
      hit.push(k);
    }
  }
  var dbg = false;
  try { dbg = !!(JSON.parse($argument || '{}').debug); } catch (e) {}
  if (dbg && hit.length) console.log('[floaty] req drop-cache: ' + hit.join(','));
  $done({ headers: H });
})();
