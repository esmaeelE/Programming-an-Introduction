/* Custom behavior for the C++20 Quick Syntax Reference mdBook:
   - reading progress bar at the top of the page
   - "back to top" button for long chapters
   - hover permalinks on headings
*/
(function () {
    "use strict";

    /* ---------- Reading progress bar ---------- */
    var progress = document.createElement("div");
    progress.className = "cb-progress";
    progress.setAttribute("aria-hidden", "true");
    document.body.appendChild(progress);

    var ticking = false;
    function updateProgress() {
        var doc = document.documentElement;
        var max = doc.scrollHeight - window.innerHeight;
        var ratio = max > 0 ? Math.min(Math.max(window.scrollY / max, 0), 1) : 0;
        progress.style.transform = "scaleX(" + ratio.toFixed(4) + ")";
        ticking = false;
    }
    window.addEventListener(
        "scroll",
        function () {
            if (!ticking) {
                ticking = true;
                window.requestAnimationFrame(updateProgress);
            }
        },
        { passive: true }
    );
    window.addEventListener("resize", updateProgress, { passive: true });
    updateProgress();

    /* ---------- Back to top ---------- */
    var button = document.createElement("button");
    button.type = "button";
    button.className = "cb-back-to-top";
    button.textContent = "\u2191";
    button.title = "Back to top";
    button.setAttribute("aria-label", "Back to top of page");
    document.body.appendChild(button);

    function updateButton() {
        var show = window.scrollY > 600 || window.pageYOffset > 600;
        button.classList.toggle("visible", show);
    }

    window.addEventListener("scroll", updateButton, { passive: true });
    updateButton();

    button.addEventListener("click", function () {
        var reduce =
            window.matchMedia &&
            window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    });

    /* ---------- Heading permalinks ---------- */
    document.addEventListener("DOMContentLoaded", function () {
        var main = document.querySelector(".content main");
        if (!main) return;
        var headings = main.querySelectorAll("h2[id], h3[id], h4[id]");
        headings.forEach(function (heading) {
            var link = document.createElement("a");
            link.className = "cb-anchor";
            link.href = "#" + heading.id;
            link.textContent = "#";
            link.title = "Link to this section";
            link.setAttribute("aria-label", "Link to this section");
            heading.appendChild(link);
        });
    });

    /* ---------- Copy-to-clipboard buttons on code blocks ---------- */
    function cbLegacyCopy(text) {
        return new Promise(function (resolve, reject) {
            var ta = document.createElement("textarea");
            ta.value = text;
            ta.setAttribute("readonly", "");
            ta.style.position = "fixed";
            ta.style.top = "-1000px";
            ta.style.opacity = "0";
            document.body.appendChild(ta);
            ta.select();
            var ok = false;
            try {
                ok = document.execCommand("copy");
            } catch (e) {
                ok = false;
            }
            document.body.removeChild(ta);
            if (ok) resolve();
            else reject(new Error("copy failed"));
        });
    }

    function cbCopy(text) {
        var legacy = function () {
            return cbLegacyCopy(text);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
            return navigator.clipboard.writeText(text).catch(legacy);
        }
        return legacy();
    }

    document.addEventListener("DOMContentLoaded", function () {
        var main = document.querySelector(".content main");
        if (!main) return;
        main.querySelectorAll("pre").forEach(function (pre) {
            if (
                pre.parentElement &&
                pre.parentElement.classList.contains("cb-pre-wrap")
            )
                return;

            // Wrap the pre so the button stays fixed when code scrolls sideways
            var wrap = document.createElement("div");
            wrap.className = "cb-pre-wrap";
            pre.parentNode.insertBefore(wrap, pre);
            wrap.appendChild(pre);

            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "copy-button";
            btn.textContent = "Copy";
            btn.title = "Copy code to clipboard";
            btn.setAttribute("aria-label", "Copy code to clipboard");
            wrap.appendChild(btn);

            btn.addEventListener("click", function () {
                var code = pre.querySelector("code");
                var text = (code || pre).textContent;

                var done = function () {
                    btn.textContent = "Copied!";
                    btn.classList.add("copied");
                    clearTimeout(btn._cbTimer);
                    btn._cbTimer = setTimeout(function () {
                        btn.textContent = "Copy";
                        btn.classList.remove("copied");
                    }, 1600);
                };
                var fail = function () {
                    btn.textContent = "Copy failed";
                    clearTimeout(btn._cbTimer);
                    btn._cbTimer = setTimeout(function () {
                        btn.textContent = "Copy";
                    }, 1600);
                };

                cbCopy(text).then(done, fail);
            });
        });
    });
})();
