import unittest,os,base64,re,urllib.request
from unittest.mock import patch
import convert as c
class ConvertFixes(unittest.TestCase):
 def test_auth_scope(self):
  class Response:
   def __enter__(self):return self
   def __exit__(self,*args):pass
   def read(self):return b'ok'
  urls=['https://api.github.com/repos/x','http://api.github.com/x','https://evil.example/?x=api.github.com','https://api.github.com.evil.example/','https://api.github.com@evil.example/','https://raw.githubusercontent.com/x']
  with patch.dict(os.environ,{'GITHUB_TOKEN':'fake-test-token'}):
   for url in urls:
    with self.subTest(url=url),patch('urllib.request.OpenerDirector.open',return_value=Response()) as opened:
     self.assertEqual(c.fetch(url,ua='test-agent',timeout=7),'ok'); req=opened.call_args.args[0]
     self.assertEqual(bool(req.get_header('Authorization')),url==urls[0]); self.assertEqual(req.get_header('User-agent'),'test-agent');self.assertEqual(opened.call_args.kwargs['timeout'],7)
 def test_redirects(self):
  h=c._SafeRedirectHandler()
  for code in [301,302,303,307,308]:
   for url,keep in [('https://api.github.com/next',True),('https://else.example/',False),('http://api.github.com/',False),('https://api.github.com:444/',False)]:
    with self.subTest(code=code,url=url):
     req=urllib.request.Request('https://api.github.com/start',headers={'Authorization':'Bearer fake'})
     nxt=h.redirect_request(req,None,code,'',{},url);self.assertEqual(bool(nxt.get_header('Authorization')),keep)
     if not keep:
      back=h.redirect_request(nxt,None,302,'',{},'https://api.github.com/back');self.assertFalse(back.get_header('Authorization'))
 def render(self,mock):
  text,_=c.convert({'name':'test','http':{'mock':[dict(match='^https://example.com/',**mock)]}})
  return next(x for x in text.splitlines() if x.startswith('^'))
 def test_base64_and_headers(self):
  raw=b'\x00\xffbinary\r\n'; s=self.render({'base64':base64.b64encode(raw).decode(),'text':'ignored','status-code':404,'headers':{'Content-Type':'application/custom','X-Test':'a|b "中文"'}})
  data=re.search(r'data="([^"]*)"',s)[1]; self.assertEqual(base64.b64decode(data),raw);self.assertIn('status-code=404',s)
  head=base64.b64decode(re.search(r'header="([^"]*)"',s)[1]).decode();self.assertIn('Content-Type: application/custom',head);self.assertIn('X-Test: a|b "中文"',head)
 def test_text_bytes(self):
  for text in ['  padded  ','   ','line\nnext','back\\slash','中文','']:
   with self.subTest(text=text):
    s=self.render({'text':text}); value=re.search(r'data="([^"]*)"',s)[1];actual=base64.b64decode(value) if 'data-type=base64' in s else value.encode();self.assertEqual(actual,text.encode())
 def test_empty_base64(self):
  s=self.render({'base64':'','status-code':204,'headers':{'X-Test':'yes'}});self.assertIn('data-type=base64 data=""',s);self.assertIn('status-code=204',s);self.assertIn('header=',s)
 def test_content_type(self):
  s=self.render({'text':'{}','headers':{'content-type':'custom/type'}}); h=base64.b64decode(re.search(r'header="([^"]*)"',s)[1]).decode();self.assertEqual(h,'content-type: custom/type')

 def test_stash_syntax_audit(self):
  text,_=c.convert({'name':'t','rules':['DOMAIN,ads.test,REJECT-NO-DROP','NETWORK,udp,REJECT','MATCH,DIRECT'],'http':{'body-rewrite':['^https://a.test/ response-json-del data.ads','^https://a.test/ response-json-add data.x 1'],'script':[{'name':'s','type':'response','match':'^https://a.test/','engine':'webkit'}]},'script-providers':{'s':{'url':'https://example.test/s.js'}},'event':{'script':[{'name':'s','event':'network-changed'}]}})
  self.assertIn('DOMAIN,ads.test,REJECT-NO-DROP',text)
  self.assertIn('PROTOCOL,UDP,REJECT',text)
  self.assertNotIn('MATCH,',text); self.assertNotIn('FINAL,',text)
  self.assertIn("del(.data.ads)",text)
  self.assertIn('if .data.x == null',text)
  self.assertIn('engine=webview',text)
  self.assertIn('type=event,event-name=network-changed',text)
 def test_args_escape_literal(self):
  self.assertEqual(c.subst('$${args.region} ${args.x}',{}),'${args.region} {{{x}}}')
 def test_mini_yaml_replace_directive(self):
  data=c.parse_yaml('name: t\nrules: #!replace\n  - DOMAIN,a.test,REJECT\n')
  self.assertEqual(data.get('rules'),['DOMAIN,a.test,REJECT'])
if __name__=='__main__':unittest.main()
