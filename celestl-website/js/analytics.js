// Analytics. Paste your IDs below, commit, and they load on every page.
//  - Google Analytics 4: analytics.google.com -> Admin -> Data streams -> Web -> Measurement ID (G-XXXXXXXXXX)
//  - Microsoft Clarity (free heatmaps + recordings): clarity.microsoft.com -> Settings -> Project ID
var GA_ID = '';       // e.g. 'G-AB12CD34EF'
var CLARITY_ID = '';  // e.g. 'q1w2e3r4t5'

window.celestlLoadAnalytics = function () {
  if (window.__celestlAnalytics) return; window.__celestlAnalytics = true;
  if (location.hostname === 'localhost' || location.hostname === '127.0.0.1' || location.hostname.endsWith('.vercel.app')) return; // don't count previews
  if (GA_ID) {
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID; document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date()); gtag('config', GA_ID);
  }
  if (CLARITY_ID) {
    (function (c, l, a, r, i, t, y) { c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); }; t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i; y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y); })(window, document, 'clarity', 'script', CLARITY_ID);
  }
};
// Loads only after the visitor accepts analytics cookies (see the cookie banner in main.js).
try { if (localStorage.getItem('cookie_consent') === 'yes') window.celestlLoadAnalytics(); } catch (e) {}
