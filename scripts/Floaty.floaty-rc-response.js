/**
 * 浮现 Floaty · Pro 权益注入(Stash 版,署名 your98k)
 *
 * 权益与商品标识来自 RevenueCat 的 /v1/product_entitlement_mapping 实测:
 *   com.enjoyio.floaty.pro.monthly / .yearly / .lifetime
 *   → entitlements: floaty_pro、浮现_pro
 *
 * 同时写三处,是因为 RevenueCat 有两套权益计算路径:
 *   1. 服务端算好下发 entitlements —— 读 entitlements
 *   2. 客户端按 product_entitlement_mapping 自己算 —— 读 subscriptions / non_subscriptions
 * 只写其中一处,换一套计算模式就整包失效。两处都写才不会「有时生效有时不生效」。
 *
 * 硬纪律:不重建整个响应,只在已有结构上补写;结构不符一律放行,绝不让付费页报错。
 */
(function () {
  var opt = {};
  try { opt = JSON.parse($argument || '{}') || {}; } catch (e) { opt = {}; }

  var DBG = !!opt.debug;
  function log() {
    if (!DBG) return;
    var a = Array.prototype.slice.call(arguments);
    console.log('[floaty] ' + a.join(' '));
  }

  if (opt.enable === false) { log('skip: disabled'); $done({}); return; }

  // 内层守卫:不依赖 Stash 的 match 兜住。match 一旦被写宽或手改,
  // 这里还能挡住 /v1/receipts 等其它 RevenueCat 调用不被污染。
  var url = ($request && $request.url) ? String($request.url) : '';
  if (!/\/v1\/subscribers\//.test(url)) {
    log('skip: not subscribers api');
    $done({});
    return;
  }

  var body = $response && $response.body;
  if (!body || typeof body !== 'string') { log('skip: empty body'); $done({}); return; }

  var root;
  try { root = JSON.parse(body); } catch (e) { log('skip: parse error'); $done({}); return; }
  if (!root || typeof root !== 'object') { log('skip: not object'); $done({}); return; }

  var sub = root.subscriber;
  if (!sub || typeof sub !== 'object') { log('skip: not customer-info payload'); $done({}); return; }

  var days = parseInt(opt.days, 10);
  if (!isFinite(days) || days <= 0) days = 3650;

  var plan = (opt.plan == null) ? 'yearly' : String(opt.plan);
  if (plan !== 'monthly' && plan !== 'yearly' && plan !== 'lifetime') plan = 'yearly';

  var PRODUCTS = {
    monthly: 'com.enjoyio.floaty.pro.monthly',
    yearly: 'com.enjoyio.floaty.pro.yearly',
    lifetime: 'com.enjoyio.floaty.pro.lifetime'
  };
  var ENTITLEMENTS = ['floaty_pro', '浮现_pro'];

  var now = Date.now();
  function iso(ms) {
    return new Date(ms).toISOString().replace(/\.\d{3}Z$/, 'Z');
  }
  var purchaseDate = iso(now - 86400000);
  var expiresDate = iso(now + days * 86400000);
  var productId = PRODUCTS[plan];
  // 交易号用秒级时间戳派生,同一秒内重复执行结果不变(幂等回归会比对两次输出)
  var stampSec = Math.floor(now / 1000);

  // 买断和订阅在 RevenueCat 里是两种结构,不能混写。依据 SDK 源码:
  //  - EntitlementInfo.swift: isLifetime = (expirationDate == nil)
  //    真实买断的 expires_date 就是 null;写成未来时间会被当成「订阅」。
  //  - CustomerInfo+ActiveDates.swift: isDateActive(nil) = true
  //    所以 null 不影响生效,只是把性质标成永久。
  //  - 官方 customerInfo 示例:买断商品只出现在 non_subscriptions,不在 subscriptions 里。
  //    EntitlementInfo 的 expirationDate 取自 subscriptions 那条,没有记录即 null。
  var isLifetime = (plan === 'lifetime');

  // 1) entitlements —— 服务端计算模式走这里
  if (!sub.entitlements || typeof sub.entitlements !== 'object') sub.entitlements = {};
  for (var i = 0; i < ENTITLEMENTS.length; i++) {
    var id = ENTITLEMENTS[i];
    var old = (sub.entitlements[id] && typeof sub.entitlements[id] === 'object') ? sub.entitlements[id] : {};
    sub.entitlements[id] = {
      expires_date: isLifetime ? null : expiresDate,
      grace_period_expires_date: null,
      product_identifier: productId,
      purchase_date: old.purchase_date || purchaseDate
    };
  }

  // 2) subscriptions / non_subscriptions —— 客户端自算模式走这里
  if (!sub.subscriptions || typeof sub.subscriptions !== 'object') sub.subscriptions = {};
  if (!sub.non_subscriptions || typeof sub.non_subscriptions !== 'object') sub.non_subscriptions = {};

  if (isLifetime) {
    // 买断只写 non_subscriptions,值是「交易记录数组」(写成对象会让整包解码失败)。
    // transaction_id / store_transaction_id 是 NonSubscriptionTransaction 构造器的
    // guard let 条件,缺任何一个这条记录会被 compactMap 静默丢弃 —— 权益照样生效,
    // 但 Customer Center 的购买列表会是空的(显示「未找到订阅」),且不报错。
    sub.non_subscriptions[productId] = [{
      id: 'fx' + stampSec.toString(36),
      is_sandbox: false,
      purchase_date: purchaseDate,
      store: 'app_store',
      transaction_id: 'fx' + stampSec.toString(36),
      store_transaction_id: String(2000000000000000 + (stampSec % 1000000000000000))
    }];
  } else {
    // 订阅:subscriptions 里一条完整记录,purchase_date / period_type / store / expires_date 缺一不可。
    var prev = (sub.subscriptions[productId] && typeof sub.subscriptions[productId] === 'object')
      ? sub.subscriptions[productId] : {};
    sub.subscriptions[productId] = {
      billing_issues_detected_at: null,
      expires_date: expiresDate,
      grace_period_expires_date: null,
      is_sandbox: false,
      original_purchase_date: prev.original_purchase_date || purchaseDate,
      ownership_type: 'PURCHASED',
      period_type: 'normal',
      purchase_date: prev.purchase_date || purchaseDate,
      store: 'app_store',
      unsubscribe_detected_at: null
    };
  }

  // 3) 让「管理订阅」入口指向系统订阅页,避免指向 null 时点了没反应
  sub.management_url = 'https://apps.apple.com/account/subscriptions';
  if (!sub.original_application_version) sub.original_application_version = '1.1.0';

  var text;
  try { text = JSON.stringify(root); } catch (e) { log('skip: stringify error'); $done({}); return; }

  var headers = $response.headers || {};
  var STRIP = ['content-length', 'content-encoding', 'transfer-encoding', 'etag', 'x-signature'];
  for (var k in headers) {
    if (!Object.prototype.hasOwnProperty.call(headers, k)) continue;
    if (STRIP.indexOf(String(k).toLowerCase()) >= 0) delete headers[k];
  }

  log('ok: plan=' + plan + ' ent=' + ENTITLEMENTS.join('/') + ' lifetime=' + isLifetime + ' exp=' + (isLifetime ? 'null(never)' : expiresDate));
  $done({ body: text, headers: headers });
})();
