(function () {
  var src = $request.headers || {};
  var out = {};
  for (var k in src) {
    if (Object.prototype.hasOwnProperty.call(src, k) && !/^(if-none-match|if-modified-since|if-unmodified-since)$/i.test(k)) out[k] = src[k];
  }
  out['Cache-Control'] = 'no-cache';
  out['Pragma'] = 'no-cache';
  $done({ headers: out });
})();
