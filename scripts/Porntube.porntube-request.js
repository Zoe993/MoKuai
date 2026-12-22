(function () {
  var headers = $request.headers || {};
  var outHeaders = null;
  var authKey = null;
  for (var k in headers) if (/^authorization$/i.test(k)) authKey = k;
  if (authKey) {
    var hv = String(headers[authKey] || '');
    if (/^Bearer\s*(undefined|null)?\s*$/i.test(hv) || !hv.replace(/\s/g, '')) {
      outHeaders = {};
      for (var k2 in headers) if (k2 !== authKey) outHeaders[k2] = headers[k2];
    }
  }
  var body = typeof $request.body === 'string' ? $request.body : '';
  var newBody = null;
  if (body) {
    try {
      var o = JSON.parse(body);
      if (o && typeof o === 'object') {
        var ch = false;
        if (!o.app) { o.app = String(headers.Host || headers.host || (($request.url || '').match(/^https?:\/\/([^\/]+)/) || [])[1] || ''); ch = true; }
        if (!o.version) { o.version = '260901'; ch = true; }
        if (o.isStandalone === undefined) { o.isStandalone = false; ch = true; }
        if (!o.theLink) { o.theLink = 'novaluenull'; ch = true; }
        if (ch) newBody = JSON.stringify(o);
      }
    } catch (e) {}
  }
  var ret = {};
  if (newBody !== null) ret.body = newBody;
  if (outHeaders !== null) ret.headers = outHeaders;
  $done(ret);
})();
