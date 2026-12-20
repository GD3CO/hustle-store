/* Hustle store free page-view + checkout-click counter (in-house, $0).
 * Sends {e, p, s, r, m} to the fleet's own Supabase Edge Function (hustle-track).
 * No cookies, no IPs stored, no user agent, no third-party tracker. Respects Do Not Track.
 */
(function () {
  var ENDPOINT = "https://sxgpbqgmmdnzuqbmjcjo.supabase.co/functions/v1/hustle-track";
  if (navigator.doNotTrack === "1" || window.doNotTrack === "1") return;
  var path = location.pathname;
  var m = path.match(/\/p\/([^\/]+)\.html$/);
  var slug = m ? m[1] : null;
  function send(e, method) {
    var body = JSON.stringify({ e: e, p: path, s: slug, r: document.referrer || null, m: method || null });
    try {
      fetch(ENDPOINT, { method: "POST", mode: "cors", keepalive: true, headers: { "content-type": "text/plain" }, body: body }).catch(function () {});
    } catch (err) { /* never break the page */ }
  }
  send("pageview");
  document.addEventListener("click", function (ev) {
    var el = ev.target && ev.target.closest ? ev.target.closest("a,button") : null;
    if (!el) return;
    if (el.classList && el.classList.contains("card-btn")) return send("checkout_click", "card");
    var href = el.getAttribute("href") || "";
    if (href.indexOf("ethereum:") === 0 || el.id === "copyw") return send("checkout_click", "usdc");
  }, true);
})();
