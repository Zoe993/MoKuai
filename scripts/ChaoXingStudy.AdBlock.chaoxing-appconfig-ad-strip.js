(function () {
  var res = (typeof $response !== 'undefined' && $response) || {};
  var body = res.body;
  if (typeof body !== 'string' || body.length === 0) { $done({}); return; }

  var json;
  try { json = JSON.parse(body); } catch (e) { $done({}); return; }

  var data = json && json.data;
  if (!data || typeof data !== 'object') { $done({}); return; }

  var changed = false;
  if (Object.prototype.hasOwnProperty.call(data, 'ad')) {
    delete data.ad;
    changed = true;
  }
  if (data.adConfig && typeof data.adConfig === 'object') {
    if (data.adConfig.openThirdLaunch !== 0) {
      data.adConfig.openThirdLaunch = 0;
      changed = true;
    }
  } else {
    data.adConfig = { openThirdLaunch: 0 };
    changed = true;
  }

  if (!changed) { $done({}); return; }

  var headers = {};
  var srcHeaders = res.headers || {};
  for (var k in srcHeaders) {
    if (Object.prototype.hasOwnProperty.call(srcHeaders, k)) {
      headers[k] = srcHeaders[k];
    }
  }
  var drop = [
    'content-length', 'content-encoding', 'transfer-encoding',
    'connection', 'etag', 'digest', 'content-md5'
  ];
  var keys = Object.keys(headers);
  for (var i = 0; i < keys.length; i++) {
    if (drop.indexOf(keys[i].toLowerCase()) !== -1) {
      delete headers[keys[i]];
    }
  }
  var out;
  try { out = JSON.stringify(json); } catch (e2) { $done({}); return; }
  $done({ body: out, headers: headers });
})();
