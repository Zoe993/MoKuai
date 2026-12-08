var cfg = {};
try { cfg = JSON.parse($argument || '{}'); } catch (e) { cfg = {}; }
if (cfg.skip !== true) { $done({}); }
var body = String(($response && $response.body) || '');
var len = body.length;
var rule = String(cfg.size || '400-600');
var hit = false;
if (rule === '<600') { hit = len < 600; }
else if (rule === '<900') { hit = len < 900; }
else { hit = (len >= 400 && len <= 600); }
if (hit) {
  $persistentStore.write('spoofed len=' + len + ' rule=' + rule, 'qd_skip_log');
  $done({ body: '{"time_stamp":1794825375,"p_encrypt":"","data":"","res":0,"msg":"\u64cd\u4f5c\u6210\u529f"}' });
} else {
  $done({});
}
