/* CryptoJS-compatible AES-256-CBC(OpenSSL Salted) + MD5 - self contained */
var PT = (function () {
  var MD5_K = [], MD5_S = [];
  (function () {
    for (var i = 0; i < 64; i++) MD5_K[i] = (Math.floor(Math.abs(Math.sin(i + 1)) * 0x100000000)) | 0;
    var sh = [7, 12, 17, 22, 5, 9, 14, 20, 4, 11, 16, 23, 6, 10, 15, 21];
    for (var r = 0; r < 4; r++) for (var j = 0; j < 16; j++) MD5_S[r * 16 + j] = sh[r * 4 + (j % 4)];
  })();
  function md5(bytes) {
    var i;
    var l = bytes.length;
    var msg = [];
    for (i = 0; i < (((l + 8) >> 6) + 1) * 16; i++) msg[i] = 0;
    for (i = 0; i < l; i++) msg[i >> 2] |= bytes[i] << ((i % 4) * 8);
    msg[l >> 2] |= 0x80 << ((l % 4) * 8);
    msg[msg.length - 2] = (l * 8) >>> 0;
    msg[msg.length - 1] = Math.floor((l * 8) / 0x100000000) >>> 0;
    var a = 0x67452301, b = 0xefcdab89, c = 0x98badcfe, d = 0x10325476;
    for (var n = 0; n < msg.length; n += 16) {
      var M = msg.slice(n, n + 16);
      var A = a, B = b, C = c, D = d;
      for (i = 0; i < 64; i++) {
        var F, g;
        if (i < 16) { F = (B & C) | (~B & D); g = i; }
        else if (i < 32) { F = (D & B) | (~D & C); g = (5 * i + 1) % 16; }
        else if (i < 48) { F = B ^ C ^ D; g = (3 * i + 5) % 16; }
        else { F = C ^ (B | ~D); g = (7 * i) % 16; }
        var tmp = D; D = C; C = B;
        var sum = (A + F + MD5_K[i] + M[g]) | 0;
        var sh = MD5_S[i];
        B = (B + ((sum << sh) | (sum >>> (32 - sh)))) | 0;
        A = tmp;
      }
      a = (a + A) | 0; b = (b + B) | 0; c = (c + C) | 0; d = (d + D) | 0;
    }
    var out = new Uint8Array(16);
    var w = [a, b, c, d];
    for (i = 0; i < 4; i++) { out[i * 4] = w[i] & 255; out[i * 4 + 1] = (w[i] >>> 8) & 255; out[i * 4 + 2] = (w[i] >>> 16) & 255; out[i * 4 + 3] = (w[i] >>> 24) & 255; }
    return out;
  }
  function utf8Bytes(str) {
    var out = [];
    for (var i = 0; i < str.length; i++) {
      var c = str.charCodeAt(i);
      if (c < 0x80) out.push(c);
      else if (c < 0x800) { out.push(0xc0 | (c >> 6), 0x80 | (c & 63)); }
      else if (c < 0xd800 || c >= 0xe000) { out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
      else { i++; c = 0x10000 + (((c & 0x3ff) << 10) | (str.charCodeAt(i) & 0x3ff)); out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63)); }
    }
    return new Uint8Array(out);
  }
  function utf8Str(bytes) {
    var s = "", i = 0;
    while (i < bytes.length) {
      var c = bytes[i++];
      if (c < 0x80) s += String.fromCharCode(c);
      else if (c < 0xe0) s += String.fromCharCode(((c & 31) << 6) | (bytes[i++] & 63));
      else if (c < 0xf0) s += String.fromCharCode(((c & 15) << 12) | ((bytes[i++] & 63) << 6) | (bytes[i++] & 63));
      else { var cp = (((c & 7) << 18) | ((bytes[i++] & 63) << 12) | ((bytes[i++] & 63) << 6) | (bytes[i++] & 63)) - 0x10000; s += String.fromCharCode(0xd800 + (cp >> 10), 0xdc00 + (cp & 0x3ff)); }
    }
    return s;
  }
  function b64ToBytes(b64) {
    var bin = atob(String(b64).replace(/\s/g, ""));
    var out = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
    return out;
  }
  function bytesToB64(bytes) {
    var s = "";
    for (var i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]);
    return btoa(s);
  }
  /* --- GF(256) + SBOX --- */
  function gmul(a, b) {
    var p = 0;
    for (var i = 0; i < 8; i++) {
      if (b & 1) p ^= a;
      var hi = a & 0x80; a = (a << 1) & 0xff; if (hi) a ^= 0x1b;
      b >>= 1;
    }
    return p;
  }
  function gpow(a, n) { var r = 1; while (n > 0) { if (n & 1) r = gmul(r, a); a = gmul(a, a); n >>= 1; } return r; }
  var SBOX = new Array(256), INV = new Array(256);
  (function () {
    for (var a = 0; a < 256; a++) {
      var inv = a === 0 ? 0 : gpow(a, 254);
      var s = inv ^ ((inv << 1) | (inv >> 7)) ^ ((inv << 2) | (inv >> 6)) ^ ((inv << 3) | (inv >> 5)) ^ ((inv << 4) | (inv >> 4)) ^ 0x63;
      SBOX[a] = s & 0xff; INV[SBOX[a]] = a;
    }
  })();
  /* --- AES-256 key schedule --- */
  function expandKey(key) {
    var Nk = 8, Nr = 14, w = new Array(4 * (Nr + 1));
    for (var i = 0; i < Nk; i++) w[i] = [key[4 * i], key[4 * i + 1], key[4 * i + 2], key[4 * i + 3]];
    for (i = Nk; i < 4 * (Nr + 1); i++) {
      var t = w[i - 1].slice(0);
      if (i % Nk === 0) {
        t = [SBOX[t[1]] ^ (i / Nk), SBOX[t[2]], SBOX[t[3]], SBOX[t[0]]];
        // note: Rcon goes on first byte
        var rc = 1; for (var k = 0; k < (i / Nk) - 1; k++) rc = gmul(rc, 2);
        t[0] = t[0] ^ 0; // SBOX[t[1]] already includes ; adjust below
        t = [SBOX[(w[i - 1][1])] ^ rc, SBOX[w[i - 1][2]], SBOX[w[i - 1][3]], SBOX[w[i - 1][0]]];
      } else if (i % Nk === 4) {
        t = [SBOX[t[0]], SBOX[t[1]], SBOX[t[2]], SBOX[t[3]]];
      }
      w[i] = [w[i - Nk][0] ^ t[0], w[i - Nk][1] ^ t[1], w[i - Nk][2] ^ t[2], w[i - Nk][3] ^ t[3]];
    }
    return w;
  }
  function addRK(st, w, r) { for (var c = 0; c < 4; c++) for (var rr = 0; rr < 4; rr++) st[c * 4 + rr] ^= w[r * 4 + c][rr]; }
  function subBytes(st, inv) { for (var i = 0; i < 16; i++) st[i] = inv ? INV[st[i]] : SBOX[st[i]]; }
  function shiftRows(st, inv) {
    for (var r = 1; r < 4; r++) {
      var row = [st[r], st[4 + r], st[8 + r], st[12 + r]];
      for (var c = 0; c < 4; c++) {
        var src = inv ? (c - r + 4) % 4 : (c + r) % 4;
        st[c * 4 + r] = row[src];
      }
    }
  }
  function mixCols(st, inv) {
    var M = inv ? [[14, 11, 13, 9], [9, 14, 11, 13], [13, 9, 14, 11], [11, 13, 9, 14]] : [[2, 3, 1, 1], [1, 2, 3, 1], [1, 1, 2, 3], [3, 1, 1, 2]];
    for (var c = 0; c < 4; c++) {
      var col = [st[c * 4], st[c * 4 + 1], st[c * 4 + 2], st[c * 4 + 3]];
      for (var r = 0; r < 4; r++) {
        var v = 0;
        for (var k = 0; k < 4; k++) v ^= gmul(col[k], M[r][k]);
        st[c * 4 + r] = v;
      }
    }
  }
  function encryptBlock(block, w) {
    var st = block.slice(0);
    addRK(st, w, 0);
    for (var r = 1; r <= 14; r++) {
      subBytes(st, false); shiftRows(st, false);
      if (r < 14) mixCols(st, false);
      addRK(st, w, r);
    }
    return st;
  }
  function decryptBlock(block, w) {
    var st = block.slice(0);
    addRK(st, w, 14);
    for (var r = 13; r >= 0; r--) {
      shiftRows(st, true); subBytes(st, true); addRK(st, w, r);
      if (r > 0) mixCols(st, true);
    }
    return st;
  }
  function evpKey(passBytes, salt) {
    // need 48 bytes: key(32) + iv(16), iterative MD5
    var d = new Uint8Array(0), prev = new Uint8Array(0);
    while (d.length < 48) {
      var buf = new Uint8Array(prev.length + passBytes.length + salt.length);
      buf.set(prev, 0); buf.set(passBytes, prev.length); buf.set(salt, prev.length + passBytes.length);
      prev = md5(buf);
      var nd = new Uint8Array(d.length + prev.length); nd.set(d, 0); nd.set(prev, d.length); d = nd;
    }
    return { key: d.slice(0, 32), iv: d.slice(32, 48) };
  }
  function cbcEncrypt(key, iv, ptBytes) {
    var pad = 16 - (ptBytes.length % 16);
    var data = new Uint8Array(ptBytes.length + pad);
    data.set(ptBytes, 0);
    for (var i = 0; i < pad; i++) data[ptBytes.length + i] = pad;
    var w = expandKey(key);
    var out = new Uint8Array(data.length);
    var prev = iv;
    for (var off = 0; off < data.length; off += 16) {
      var blk = new Uint8Array(16);
      for (var j = 0; j < 16; j++) blk[j] = data[off + j] ^ prev[j];
      var enc = encryptBlock(blk, w);
      out.set(enc, off);
      prev = enc;
    }
    return out;
  }
  function cbcDecrypt(key, iv, ctBytes) {
    var w = expandKey(key);
    var out = new Uint8Array(ctBytes.length);
    var prev = iv;
    for (var off = 0; off < ctBytes.length; off += 16) {
      var blk = ctBytes.slice(off, off + 16);
      var dec = decryptBlock(blk, w);
      for (var j = 0; j < 16; j++) out[off + j] = dec[j] ^ prev[j];
      prev = blk;
    }
    var pad = out[out.length - 1];
    if (pad < 1 || pad > 16) pad = 0;
    return out.slice(0, out.length - pad);
  }
  function randomSalt() {
    var salt = new Uint8Array(8);
    if (typeof crypto !== "undefined" && crypto.getRandomValues) crypto.getRandomValues(salt);
    else for (var i = 0; i < 8; i++) salt[i] = Math.floor(Math.random() * 256);
    return salt;
  }
  function decrypt(ctB64, pass) {
    var raw = b64ToBytes(ctB64);
    if (raw[0] !== 0x53 || raw[1] !== 0x61 || raw[2] !== 0x6c || raw[3] !== 0x74) throw new Error("not salted");
    var salt = raw.slice(8, 16), ct = raw.slice(16);
    var k = evpKey(utf8Bytes(pass), salt);
    return utf8Str(cbcDecrypt(k.key, k.iv, ct));
  }
  function encrypt(text, pass) {
    var salt = randomSalt();
    var k = evpKey(utf8Bytes(pass), salt);
    var ct = cbcEncrypt(k.key, k.iv, utf8Bytes(text));
    var out = new Uint8Array(16 + ct.length);
    out.set([0x53, 0x61, 0x6c, 0x74, 0x65, 0x64, 0x5f, 0x5f], 0);
    out.set(salt, 8); out.set(ct, 16);
    return bytesToB64(out);
  }
  return { md5: md5, decrypt: decrypt, encrypt: encrypt, utf8Bytes: utf8Bytes, utf8Str: utf8Str };
})();

(function () {
  var t0 = Date.now();
  var cfg = {};
  try { cfg = JSON.parse($argument || '{}'); } catch (e) { cfg = {}; }
  var LEVELS = { off: 0, error: 1, warn: 2, info: 3, debug: 4, all: 5 };
  var lvl = LEVELS[String(cfg.logLevel || 'info').toLowerCase()];
  if (lvl === undefined) lvl = 3;
  function emit(min, text) { if (lvl >= LEVELS[min]) console.log(text); }
  function finish(body) {
    emit('info', '🚩 执行结束!');
    emit('info', '🕛 ' + ((Date.now() - t0) / 1000).toFixed(3) + ' 秒');
    $done(body || {});
  }
  function textOf(b) {
    if (b === null || b === undefined) return '';
    if (typeof b === 'string') return b;
    try {
      if (typeof Uint8Array !== 'undefined' && b instanceof Uint8Array) return PT.utf8Str(b);
      if (typeof ArrayBuffer !== 'undefined' && b instanceof ArrayBuffer) return PT.utf8Str(new Uint8Array(b));
      if (b.buffer && typeof b.byteLength === 'number') return PT.utf8Str(new Uint8Array(b.buffer, b.byteOffset || 0, b.byteLength));
    } catch (e) {}
    return String(b);
  }
  var raw = textOf($response && $response.body);
  if (!raw) { finish(); return; }
  var outer;
  try { outer = JSON.parse(raw); } catch (e) { finish(); return; }
  if (!outer || typeof outer.r !== 'string') { finish(); return; }
  var data;
  try { data = JSON.parse(PT.decrypt(outer.r, 'xxx')); } catch (e2) { emit('error', '解密失败: ' + e2); finish(); return; }

  var api = '';
  try {
    var qb = textOf($request && $request.body);
    if (qb) { var qo = JSON.parse(qb); if (qo && typeof qo.url === 'string') api = qo.url; }
  } catch (e3) {}

  var isAds = /^\/getAdsList(\?|$)/.test(api);
  var isPromos = /^\/getHolidayPromos(\?|$)/.test(api);
  var isDetail = /^\/sevenVideos\/[^\/?]+/.test(api);
  var isList = /^\/(?:sevenVideos\?|searchSevenVideos\b|sevenVideoFavs\b)/.test(api);
  if (!api) {
    if (Object.prototype.toString.call(data) === '[object Array]') {
      for (var i = 0; i < data.length; i++) { if (data[i] && data[i].vId) { isList = true; break; } }
    } else if (data && typeof data === 'object') {
      if (data.site) isPromos = true;
      else if (data.list && data.list.length && data.list[0] && data.list[0].location !== undefined) isAds = true;
      else if (data.m3u8s !== undefined || data.m3u8Type !== undefined || data.m3u8 !== undefined) isDetail = true;
    }
  }
  function head(t) { emit('info', '▼ Response ' + (t || api || '') + ':'); }
  function line(t) { emit('info', '  ℹ️ ' + t); }
  var changed = false;

  if (isAds) {
    if (data && Object.prototype.toString.call(data.list) === '[object Array]') {
      if (data.list.length > 0) { data.list = []; changed = true; }
    }
    head('/getAdsList'); line('ads cleared');
  } else if (isPromos) {
    var s = data && data.site;
    if (s && typeof s === 'object') {
      if (s.freeViewsNum !== 999999999) { s.freeViewsNum = 999999999; changed = true; }
      if (s.freeTrialCount !== 999999) { s.freeTrialCount = 999999; changed = true; }
      if (s.freeTrialCount_posts !== 999999) { s.freeTrialCount_posts = 999999; changed = true; }
      if (s.views_vip !== 999999999) { s.views_vip = 999999999; changed = true; }
    }
    if (data && Object.prototype.toString.call(data.list) === '[object Array]' && data.list.length > 0) { data.list = []; changed = true; }
    if (changed) { head('/getHolidayPromos'); line('站点配置已解锁'); }
  } else if (isDetail && data && typeof data === 'object' && Object.prototype.toString.call(data) !== '[object Array]') {
    var vid = data.id || data.vId || '';
    if (data.videoType === 'cvideo') { data.videoType = 'tvideo'; changed = true; }
    if (typeof data.views === 'number' && data.views > 100000) { data.views = 1; changed = true; }
    if (data.vip === true) { data.vip = false; changed = true; }
    if (data.downloadable !== true) { data.downloadable = true; changed = true; }
    if (Object.prototype.toString.call(data.m3u8s) !== '[object Array]') { data.m3u8s = data.m3u8 ? [data.m3u8] : []; changed = true; }
    else if (data.m3u8s.length === 0 && data.m3u8) { data.m3u8s = [data.m3u8]; changed = true; }
    var m3u8 = (data.m3u8s && data.m3u8s[0]) || data.m3u8 || '';
    head('/sevenVideos/' + vid);
    line('视频已解锁: id=' + vid + ', type=' + data.videoType + ', m3u8=' + m3u8);
  } else if (isList) {
    if (Object.prototype.toString.call(data) === '[object Array]') {
      for (var j = 0; j < data.length; j++) {
        var v = data[j];
        if (!v || typeof v !== 'object' || !v.vId) continue;
        if (v.vip === true) { v.vip = false; changed = true; }
        if (typeof v.views === 'number' && v.views > 100000) { v.views = 1; changed = true; }
      }
    }
    if (changed) { head(api); line('列表已解锁'); }
  }
  if (changed) {
    head(api || '清单');
    line('改写完成');
    try {
      var out = {};
      for (var k in outer) if (Object.prototype.hasOwnProperty.call(outer, k)) out[k] = outer[k];
      out.r = PT.encrypt(JSON.stringify(data), 'xxx');
      finish({ body: JSON.stringify(out) });
    } catch (e4) { emit('error', '重新加密失败: ' + e4); finish(); }
    return;
  }
  finish();
})();
