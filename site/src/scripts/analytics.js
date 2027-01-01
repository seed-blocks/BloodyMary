// Google Analytics 4: after the page has loaded, without any advertising signal, and switched off where the law wants to be asked first.
import { ask, id } from "../data/analytics.js";

window.dataLayer = window.dataLayer || [];
function gtag() { dataLayer.push(arguments); } // the library wants `arguments`, not a list

const never = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" };
gtag("consent", "default", { ...never, analytics_storage: "granted" });
gtag("consent", "default", { ...never, analytics_storage: "denied", region: ask });
gtag("js", new Date());
gtag("config", id, { allow_google_signals: false, allow_ad_personalization_signals: false });

const load = () => {
  const library = document.createElement("script");
  library.async = true;
  library.src = `https://www.googletagmanager.com/gtag/js?id=${id}`;
  document.head.append(library);
};
if (!navigator.globalPrivacyControl) {
  if (document.readyState === "complete") load();
  else addEventListener("load", () => setTimeout(load, 500), { once: true });
}

document.addEventListener("click", (event) => {
  const target = event.target.closest?.("a, button");
  if (target?.id === "copy") gtag("event", "copy_line");
  else if (target?.pathname?.startsWith("/docs/") && target.origin === location.origin) gtag("event", "docs_click", { link_url: target.pathname });
});
let played = false;
document.addEventListener("play", (event) => { // a video does not bubble, so this listens on the way down
  if (!played && event.target.closest?.("#demo")) { played = true; gtag("event", "demo_play"); }
}, true);
