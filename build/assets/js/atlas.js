/* AI Engineering Knowledge Atlas - standalone reader behaviour.
   Offline only: all data comes from the embedded JSON index; the script
   performs no network requests of any kind. */

(function () {
  "use strict";

  var DATA_ID = "atlas-search-index";
  var INPUT_ID = "atlas-search-input";
  var RESULTS_ID = "atlas-search-results";
  var STATUS_ID = "atlas-search-status";

  function readIndex() {
    var element = document.getElementById(DATA_ID);
    if (!element) return [];
    try {
      var parsed = JSON.parse(element.textContent || "[]");
      return Array.isArray(parsed) ? parsed : [];
    } catch (error) {
      return [];
    }
  }

  var index = readIndex();

  function normalize(value) {
    return (value || "").toString().toLowerCase();
  }

  function scoreEntry(entry, query) {
    var title = normalize(entry.title) + " " + normalize(entry.title_en);
    var codes = normalize(entry.code) + " " + normalize((entry.aliases || []).join(" "));
    var text = normalize(entry.text) + " " + normalize(entry.summary);
    var keywords = normalize((entry.keywords || []).join(" "));
    var position = title.indexOf(query);
    if (position !== -1) return 1000 - position;
    if (codes.indexOf(query) !== -1) return 800;
    if (keywords.indexOf(query) !== -1) return 600;
    if (text.indexOf(query) !== -1) return 400;
    var tokens = query.split(/\s+/).filter(Boolean);
    if (tokens.length > 1) {
      var haystack = title + " " + codes + " " + keywords + " " + text;
      var hits = tokens.filter(function (token) { return haystack.indexOf(token) !== -1; });
      if (hits.length === tokens.length) return 200;
    }
    return 0;
  }

  function snippetFor(entry, query) {
    var text = entry.text || entry.summary || "";
    if (!text) return "";
    var lower = text.toLowerCase();
    var position = lower.indexOf(query);
    if (position === -1) return text.slice(0, 80) + (text.length > 80 ? "…" : "");
    var start = Math.max(0, position - 30);
    var end = Math.min(text.length, position + query.length + 50);
    return (start > 0 ? "…" : "") + text.slice(start, end) + (end < text.length ? "…" : "");
  }

  function clearResults(list, status) {
    while (list.firstChild) list.removeChild(list.firstChild);
    status.textContent = "";
  }

  function render(query) {
    var input = document.getElementById(INPUT_ID);
    var list = document.getElementById(RESULTS_ID);
    var status = document.getElementById(STATUS_ID);
    if (!input || !list || !status) return;

    var trimmed = query.trim();
    if (!trimmed) {
      clearResults(list, status);
      return;
    }

    var normalized = normalize(trimmed);
    var matches = [];
    for (var i = 0; i < index.length; i += 1) {
      var score = scoreEntry(index[i], normalized);
      if (score > 0) matches.push({ entry: index[i], score: score });
    }
    matches.sort(function (left, right) {
      if (right.score !== left.score) return right.score - left.score;
      return left.entry.order - right.entry.order;
    });

    clearResults(list, status);
    if (!matches.length) {
      status.textContent = "没有匹配结果";
      return;
    }

    status.textContent = "找到 " + matches.length + " 个结果" + (matches.length > 12 ? "，显示前 12 个" : "");

    matches.slice(0, 12).forEach(function (match) {
      var item = document.createElement("li");
      var entry = match.entry;
      var container;
      if (entry.navigable) {
        container = document.createElement("a");
        container.href = "#" + entry.id;
        container.addEventListener("click", function () {
          input.value = "";
          clearResults(list, status);
        });
      } else {
        container = document.createElement("span");
        container.className = "result-blocked";
        container.title = "该 Module 的正文尚未发布";
      }

      var title = document.createElement("span");
      title.className = "result-title";
      title.textContent = entry.title;

      var kind = document.createElement("span");
      kind.className = "result-kind";
      kind.textContent = entry.type + " · " + entry.code;

      var snippet = document.createElement("span");
      snippet.className = "result-snippet";
      snippet.textContent = snippetFor(entry, normalized);

      title.appendChild(kind);
      container.appendChild(title);
      if (snippet.textContent) container.appendChild(snippet);

      if (entry.content_state === "unpublished") {
        var badge = document.createElement("span");
        badge.className = "result-unpublished";
        badge.textContent = "内容尚未发布";
        container.appendChild(badge);
      }

      item.appendChild(container);
      list.appendChild(item);
    });
  }

  function bindSearch() {
    var input = document.getElementById(INPUT_ID);
    if (!input) return;
    var timer = null;
    input.addEventListener("input", function () {
      if (timer) window.clearTimeout(timer);
      timer = window.setTimeout(function () { render(input.value); }, 90);
    });
    input.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        input.value = "";
        render("");
        input.blur();
      }
    });
  }

  function markActive() {
    var links = document.querySelectorAll(".nav-modules a");
    for (var i = 0; i < links.length; i += 1) links[i].removeAttribute("aria-current");
    var hash = window.location.hash.replace("#", "");
    if (!hash) return;
    // Section anchors are namespaced as sec-<Canonical ID>-<n>; keep the
    // owning Module highlighted while the reader navigates within an article.
    var navHash = hash;
    var section = hash.match(/^sec-(KA-N-[0-9]{6})-/);
    if (section) navHash = section[1];
    var selector = '.nav-modules a[href="#' + navHash.replace(/"/g, '\\"') + '"]';
    var target = document.querySelector(selector);
    if (!target) return;
    target.setAttribute("aria-current", "true");
    var track = target.closest("details");
    if (track) track.setAttribute("open", "open");
  }

  function bindShortcuts() {
    document.addEventListener("keydown", function (event) {
      if (event.key !== "/" || event.metaKey || event.ctrlKey || event.altKey) return;
      var tag = (event.target && event.target.tagName) || "";
      if (tag === "INPUT" || tag === "TEXTAREA") return;
      var input = document.getElementById(INPUT_ID);
      if (!input) return;
      event.preventDefault();
      input.focus();
    });
  }

  function init() {
    bindSearch();
    bindShortcuts();
    markActive();
    window.addEventListener("hashchange", markActive);
    var status = document.getElementById(STATUS_ID);
    if (status && index.length) {
      status.textContent = "索引 " + index.length + " 个条目，按 / 聚焦搜索";
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();