// 请求体凭据：manmanbuy_val；设备标识：慢慢买CK。
// 不依赖 URLSearchParams，不执行比价网络请求，不输出凭据。
(() => {
  const notify = (subtitle, message) => {
    try {
      console.log("[慢慢买采集] " + subtitle + "：" + message);
    } catch (e) {}
    try {
      $notification.post("京东比价", subtitle, message);
    } catch (e) {}
  };
  const parseQuery = (text) => {
    const result = Object.create(null);
    if (typeof text !== "string") return result;
    const decode = (value) => {
      try {
        return decodeURIComponent(value.replace(/\+/g, " "));
      } catch (e) {
        return value;
      }
    };
    for (const pair of text.split("&")) {
      if (!pair) continue;
      const index = pair.indexOf("=");
      const key = index < 0 ? pair : pair.slice(0, index);
      const value = index < 0 ? "" : pair.slice(index + 1);
      result[decode(key)] = decode(value);
    }
    return result;
  };

  try {
    const request = $request;
    const body = typeof request.body === "string" ? request.body : "";
    const form = parseQuery(body);
    let devId = form.c_mmbDevId;
    if (!devId) {
      const url = String(request.url || "");
      const index = url.indexOf("?");
      devId = parseQuery(index < 0 ? "" : url.slice(index + 1)).c_mmbDevId;
    }
    if (!devId) {
      const headers = request.headers || {};
      const key = Object.keys(headers).find(
        (name) => name.toLowerCase() === "cookie"
      );
      const cookie = key && typeof headers[key] === "string" ? headers[key] : "";
      for (const pair of cookie.split(";")) {
        const value = parseQuery(pair.trim()).c_mmbDevId;
        if (value) {
          devId = value;
          break;
        }
      }
    }
    if (typeof devId !== "string" || !devId.trim() || /^(null|undefined)$/i.test(devId)) {
      notify("获取ck失败", "请求中未找到有效 c_mmbDevId，请进入慢慢买 App 的「我的」重试。旧凭据未改动。");
      return;
    }
    const savedBody = form.c_mmbDevId
      ? body
      : "c_mmbDevId=" + encodeURIComponent(devId);
    const savedFull = $persistentStore.write(savedBody, "manmanbuy_val");
    const savedDev = $persistentStore.write(devId, "慢慢买CK");
    if (savedFull === true && savedDev === true) {
      notify("获取ck成功", "两种比价凭据均已保存，可返回京东查看历史价格。采集成功不代表比价接口一定可用。");
    } else {
      notify("获取ck失败", "凭据未全部写入 Stash，请重新进入「我的」采集。");
    }
  } catch (e) {
    notify("获取ck失败", "采集或存储发生异常，请查看 Stash 脚本日志并重新采集。");
  } finally {
    $done({});
  }
})();
