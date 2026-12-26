// Every page works without this script. It adds the panel under the bar, the search window, the sources on hover, the mark in the contents, the copy buttons
// the bars behind prices, the box for feedback and the 3D stage, for which it loads arm.js. The front page has a script of its own, home.js, and so has what the search finds, search.js. The lists with
// filters have listing.js, with robots.js or components.js, and the lists of text pages names.js. A concept with a calculator has calculator.js.
const root = document.body.dataset.root;

function make(tag, properties = {}, ...children) {
  const element = Object.assign(document.createElement(tag), properties);
  element.append(...children);
  return element;
}

// ---- the bar: five groups, and one panel that shows the sections of a group and what is inside them. On a narrow screen the same as a menu
// over the whole screen. Without this script each group opens to plain links ----

function sections() {
  const bar = document.querySelector(".bar");
  const menu = bar.querySelector(".menu");
  const lists = new Map(); // the plain links of each group, for when the panel does not load
  const buttons = [...bar.querySelectorAll("nav details")].map((group) => {
    const button = make("button", { type: "button", textContent: group.querySelector("summary").textContent });
    button.dataset.group = group.dataset.group;
    if (group.matches(".here")) button.setAttribute("aria-current", "true");
    button.setAttribute("aria-expanded", false);
    button.setAttribute("aria-controls", "panel");
    lists.set(button, group.querySelector("ul"));
    group.replaceWith(button);
    return button;
  });
  const rest = document.querySelectorAll(".skip, main, footer");
  const narrow = matchMedia("(max-width: 59.99em)"); // as in style.css
  const panel = make("div", { id: "panel", className: "panel", hidden: true });
  bar.append(panel);
  let filled;
  let wait;
  let shown = null; // the button whose group the panel shows
  let hovered = false; // the pointer opened it: the click that follows keeps it open

  const fill = async () => {
    const answer = await fetch(`${root}panel.html?${document.body.dataset.panel}`);
    if (!answer.ok) throw new Error(answer.status);
    panel.innerHTML = (await answer.text()).replace(/ (href|src)="/g, `$&${root}`); // before the browser asks for a picture at the wrong address
    const here = [...panel.querySelectorAll("[data-section]")].find((link) => document.body.dataset.section === link.dataset.section);
    here?.setAttribute("aria-current", "true");
  };
  const plain = () => {
    filled = undefined; // the next try may work
    panel.replaceChildren(
      ...buttons.map((button) => {
        const part = make("details", {}, make("summary", { textContent: button.textContent }), make("div", { className: "inside" }, lists.get(button).cloneNode(true)));
        part.dataset.group = button.dataset.group;
        return part;
      }),
    );
  };
  const load = () => (filled ??= fill().catch(plain));
  const part = (button) => [...panel.querySelectorAll("details")].find((one) => one.dataset.group === button.dataset.group);
  const insideOf = (button) => [...part(button).querySelectorAll("a")];

  const close = () => {
    clearTimeout(wait);
    shown = null;
    panel.hidden = true;
    for (const button of buttons) button.setAttribute("aria-expanded", false);
    menu.setAttribute("aria-expanded", false);
    menu.textContent = "Menu";
    document.documentElement.classList.remove("held");
    for (const element of rest) element.inert = false;
  };
  const open = async (button, byPointer = false) => {
    clearTimeout(wait);
    shown = button;
    hovered = byPointer;
    await load();
    if (shown !== button || narrow.matches) return;
    for (const one of panel.querySelectorAll("details")) one.open = one === part(button);
    for (const other of buttons) other.setAttribute("aria-expanded", other === button);
    panel.hidden = false;
  };
  const later = (action, time) => {
    clearTimeout(wait);
    wait = setTimeout(action, time);
  };

  const openMenu = async () => {
    menu.setAttribute("aria-expanded", true);
    menu.textContent = "Close";
    document.documentElement.classList.add("held");
    for (const element of rest) element.inert = true;
    panel.hidden = false;
    await load();
    const here = buttons.find((button) => button.hasAttribute("aria-current"));
    if (here) part(here).classList.add("here");
    for (const one of panel.querySelectorAll("details")) one.open = one === part(here ?? buttons[0]);
  };

  menu.addEventListener("click", () => (menu.getAttribute("aria-expanded") === "true" ? close() : openMenu()));
  for (const reach of ["pointerenter", "focus"]) menu.addEventListener(reach, load);
  narrow.addEventListener("change", close);

  // The pointer. A finger has no hover: its tap is a click.
  bar.addEventListener("pointerover", (event) => {
    if (event.pointerType === "touch" || narrow.matches) return;
    load();
    const button = event.target.closest("nav button");
    if (button) button === shown ? clearTimeout(wait) : later(() => open(button, true), 120);
    else if (panel.contains(event.target)) clearTimeout(wait);
    else leave();
  });
  const leave = () => {
    if (!narrow.matches && hovered) later(() => panel.contains(document.activeElement) || close(), 220);
  };
  bar.addEventListener("pointerleave", leave);
  for (const button of buttons) {
    button.addEventListener("click", () => {
      if (shown !== button) return open(button);
      if (!hovered) return close();
      hovered = false; // now it stays until somebody closes it
    });
  }
  panel.addEventListener("click", (event) => event.target.closest("a") && close());
  document.addEventListener("pointerdown", (event) => shown && !bar.contains(event.target) && close());

  // The keyboard. Enter or arrow down opens a group, Tab goes on into the open panel and out of it to the next group, Escape closes.
  bar.addEventListener("focusout", (event) => {
    if (shown && event.relatedTarget && !event.relatedTarget.closest(".bar nav, .panel, .find")) close();
  });
  bar.addEventListener("keydown", async (event) => {
    if (narrow.matches) return;
    const button = event.target.closest("nav button");
    const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
    const go = (element) => {
      event.preventDefault();
      element.focus();
    };
    if (button && event.key === "ArrowDown") {
      event.preventDefault();
      await open(button);
      insideOf(button)[0]?.focus();
    } else if (button && step) {
      const next = buttons.at((buttons.indexOf(button) + step) % buttons.length);
      if (shown) open(next);
      go(next);
    } else if (event.key === "Tab" && shown && !panel.hidden) {
      const inside = insideOf(shown);
      const at = inside.indexOf(event.target);
      if (event.target === shown && !event.shiftKey) go(inside[0]);
      else if (at === 0 && event.shiftKey) go(shown);
      else if (at === inside.length - 1 && !event.shiftKey) {
        go(buttons[buttons.indexOf(shown) + 1] ?? bar.querySelector(".search"));
        close();
      } else if (button) close(); // to another group, whose panel is not the open one
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || panel.hidden) return;
    const back = narrow.matches ? menu : shown;
    if (panel.contains(document.activeElement)) back?.focus();
    close();
  });
}

// ---- search: the window. What it finds comes from search.js and search.json, which it fetches when somebody reaches for it ----

function search() {
  const button = document.querySelector(".search");
  const address = (name) => new URL(`${root}${name}?${document.body.dataset.search}`, document.baseURI).href;
  const get = async () => {
    const [{ start }, answer] = await Promise.all([import(address("search.js")), fetch(address("search.json"))]);
    if (!answer.ok) throw new Error(answer.status);
    return { start, data: await answer.json() };
  };
  let files;
  const load = () => (files ??= get().catch(() => (files = undefined))); // the next try may work

  const box = make("dialog", { className: "find", ariaLabel: "Search the wiki" });
  box.innerHTML = `<form><label>${button.querySelector("svg").outerHTML}<input type="text" placeholder="A robot, a part, a job …" enterkeyhint="go" autocomplete="off" autocapitalize="none" spellcheck="false" role="combobox" aria-label="Search the wiki" aria-autocomplete="list" aria-expanded="false" aria-controls="results"></label><button type="button" class="close">Close</button></form>
<div class="results" id="results" role="listbox" aria-label="Results" tabindex="-1"></div>
<div class="none" hidden><p></p><ul><li><a href="${root}wiki/robots/index.html">All robots</a></li><li><a href="${root}wiki/guides/index.html">All guides</a></li><li><a class="everywhere">The full text on GitHub</a></li></ul></div>
<p class="unseen" role="status"></p>`;
  document.body.append(box);
  const input = box.querySelector("input");
  const none = box.querySelector(".none");
  let draw;

  const begin = async () => {
    const found = await load();
    if (draw) return;
    if (found) {
      draw = found.start(box, found.data, root);
      return draw();
    }
    none.querySelector("p").textContent = "The search did not load. These pages may help:";
    none.querySelector(".everywhere").hidden = true;
    none.hidden = false;
  };
  const open = () => {
    if (box.open) return;
    input.value = "";
    draw?.();
    box.showModal();
    input.focus(); // at once: a phone shows its keyboard only during the tap
    if (!draw) begin();
  };

  for (const reach of ["pointerenter", "focus"]) button.addEventListener(reach, load);
  for (const one of document.querySelectorAll(".search, .ask-search")) one.addEventListener("click", open);
  input.addEventListener("input", () => draw || begin());
  box.addEventListener("submit", (event) => event.preventDefault());
  box.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    const newTab = event.ctrlKey || event.metaKey || event.shiftKey;
    if (event.target === box || event.target.closest(".close") || (link && !newTab)) box.close();
  });
  box.addEventListener("keydown", (event) => event.key === "Escape" && event.stopPropagation()); // the menu or the panel behind stays open
  document.addEventListener("keydown", (event) => {
    const command = (event.ctrlKey || event.metaKey) && !event.altKey && !event.shiftKey && event.key.toLowerCase() === "k";
    const typing = event.target.closest?.("input:not([type=range], [type=checkbox]), textarea, select, [contenteditable]");
    const slash = event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey && !typing;
    if (!command && !slash) return;
    event.preventDefault();
    open();
  });
}

// ---- sources: a chip shows its entry of the list at the end of the page ----

function sources() {
  const chips = document.querySelectorAll(".cite");
  if (!chips.length || !HTMLElement.prototype.showPopover) return;
  let chip = null; // whose source is shown
  let tip;
  let wait;
  let finger = false;

  const close = () => {
    clearTimeout(wait);
    if (!chip) return;
    if (tip.contains(document.activeElement)) chip.focus({ preventScroll: true });
    chip.setAttribute("aria-expanded", false);
    tip.remove();
    chip = null;
  };
  const place = () => {
    const edge = 12;
    const at = chip.getBoundingClientRect();
    const width = document.documentElement.clientWidth;
    const left = Math.max(edge, Math.min(at.left - 16, width - edge - tip.offsetWidth));
    const above = at.top - tip.offsetHeight - 8;
    const free = document.querySelector(".bar").getBoundingClientRect().bottom + 4;
    tip.style.left = `${left + scrollX}px`;
    tip.style.top = `${(above > free ? above : at.bottom + 8) + scrollY}px`;
  };
  const show = (next) => {
    clearTimeout(wait);
    if (next === chip) return;
    const entry = document.querySelector(next.hash);
    if (!entry) return;
    close();
    chip = next;
    tip = make("span", { className: "source", popover: "manual" });
    tip.append(...[...entry.childNodes].map((node) => node.cloneNode(true)));
    chip.after(tip); // so that Tab goes from the chip into its source
    tip.showPopover();
    place();
    chip.setAttribute("aria-expanded", true);
  };
  const later = (action, time) => {
    clearTimeout(wait);
    wait = setTimeout(action, time);
  };

  for (const one of chips) {
    one.setAttribute("aria-describedby", one.hash.slice(1)); // read aloud with the chip
    one.setAttribute("aria-expanded", false);
  }
  const text = document.querySelector("main");
  text.addEventListener("pointerover", (event) => {
    if (event.pointerType === "touch") return;
    const over = event.target.closest(".cite");
    if (over) later(() => show(over), 90);
    else if (event.target.closest(".source")) clearTimeout(wait);
    else if (chip && !tip.contains(document.activeElement) && document.activeElement !== chip) later(close, 260);
    else if (!chip) clearTimeout(wait);
  });
  document.documentElement.addEventListener("pointerleave", () => clearTimeout(wait));
  text.addEventListener("focusin", (event) => {
    if (event.target.matches(".cite:focus-visible")) show(event.target);
  });
  text.addEventListener("focusout", (event) => {
    if (chip && event.relatedTarget && event.relatedTarget !== chip && !tip.contains(event.relatedTarget)) close();
  });
  document.addEventListener("pointerdown", (event) => {
    finger = event.pointerType === "touch";
    if (chip && !event.target.closest(".cite, .source")) close();
  });
  text.addEventListener("click", (event) => {
    const pressed = event.target.closest(".cite");
    if (!pressed) return;
    if (!finger || event.detail === 0) return close(); // a mouse or the Enter key goes to the list, as without a script
    event.preventDefault();
    pressed === chip ? close() : show(pressed);
  });
  document.addEventListener("keydown", (event) => event.key === "Escape" && close());
  document.addEventListener("scroll", (event) => event.target !== document && event.target !== tip && close(), true); // a table under the chip
  addEventListener("resize", close);
}

// ---- contents: open beside the text, closed above it, with the heading in view marked ----

function contents() {
  const box = document.querySelector(".contents");
  if (!box) return;
  const list = box.querySelector("details");
  const summary = box.querySelector("summary");
  const links = [...box.querySelectorAll("a")];
  const heads = links.map((link) => document.getElementById(decodeURIComponent(link.hash.slice(1))));
  const beside = matchMedia("(min-width: 73.75em)"); // as in style.css
  let now;
  let asked;

  const mark = () => {
    asked = false;
    if (!beside.matches) return;
    const line = innerHeight * 0.3;
    const end = scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    const at = end ? heads.length - 1 : Math.max(0, heads.findLastIndex((head) => head.getBoundingClientRect().top <= line));
    if (links[at] === now) return;
    now?.removeAttribute("aria-current");
    now = links[at];
    now.setAttribute("aria-current", "true");
    const [frame, row] = [box.getBoundingClientRect(), now.getBoundingClientRect()];
    if (row.top < frame.top || row.bottom > frame.bottom) box.scrollTop += row.top - frame.top - frame.height / 2;
  };
  const fit = () => {
    list.open = beside.matches;
    summary.tabIndex = beside.matches ? -1 : 0;
    mark();
  };
  beside.addEventListener("change", fit);
  addEventListener("scroll", () => (asked ||= Boolean(requestAnimationFrame(mark))), { passive: true });
  box.addEventListener("click", (event) => {
    if (event.target.closest("a") && !beside.matches) list.open = false; // before the jump, which then lands right
  });
  fit();
}

// ---- the checklists of the playbooks: a tick stays in this browser and goes nowhere ----

function ticks() {
  const boxes = document.querySelectorAll(".tick input");
  if (!boxes.length) return;
  const key = `ticks ${location.pathname}`;
  const name = (box) => box.getAttribute("aria-label");
  try {
    const kept = JSON.parse(localStorage.getItem(key) ?? "[]");
    for (const box of boxes) box.checked = kept.includes(name(box));
  } catch {} // the browser keeps nothing: ticking still works until the page is closed
  addEventListener("change", ({ target }) => {
    if (!target.closest(".tick")) return;
    try {
      localStorage.setItem(key, JSON.stringify([...boxes].filter((box) => box.checked).map(name)));
    } catch {}
  });
}

// ---- code and tables ----

function copyButtons() {
  for (const block of document.querySelectorAll("pre")) {
    const button = make("button", { type: "button", textContent: "Copy" });
    button.addEventListener("click", async () => {
      await navigator.clipboard.writeText(block.textContent.trimEnd());
      button.textContent = "Copied";
      setTimeout(() => (button.textContent = "Copy"), 1600);
    });
    const frame = make("div", { className: "code" });
    block.replaceWith(frame);
    frame.append(block, button);
  }
}

/** Lets the keyboard into every table and block of code that is wider than its frame. */
function sideways() {
  const watch = new ResizeObserver((changes) => {
    for (const { target: frame } of changes) {
      const wide = frame.scrollWidth > frame.clientWidth + 1;
      frame.toggleAttribute("tabindex", wide);
      if (wide) frame.tabIndex = 0;
      frame.role = wide ? "group" : null;
      frame.ariaLabel = wide ? (frame.matches("pre") ? "Code, scrolls sideways" : "Table, scrolls sideways") : null;
    }
  });
  for (const frame of document.querySelectorAll(".table, pre")) watch.observe(frame);
}

/** The bars behind prices grow once, when their table comes into view. */
function growBars() {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const watch = new IntersectionObserver((changes) => {
    for (const { target, isIntersecting } of changes) {
      if (!isIntersecting) continue;
      watch.unobserve(target);
      target.classList.remove("wait");
    }
  });
  for (const bar of document.querySelectorAll(".usd")) {
    if (bar.getBoundingClientRect().top < innerHeight) continue; // already seen
    bar.classList.add("wait");
    watch.observe(bar);
  }
}

const number = (text) => parseFloat(text.replaceAll(",", "").replace(/[^\d.-]/g, " ").trim());

function sortable(table) {
  [...table.tHead.rows[0].cells].forEach((head, column) => {
    const button = make("button", { type: "button", textContent: head.textContent });
    head.replaceChildren(button);
    button.addEventListener("click", () => {
      const up = head.getAttribute("aria-sort") !== "ascending";
      for (const other of table.tHead.rows[0].cells) other.removeAttribute("aria-sort");
      head.setAttribute("aria-sort", up ? "ascending" : "descending");
      const rows = [...table.tBodies].flatMap((part) => [...part.rows]).filter((row) => !row.matches(".group"));
      const key = (row) => row.cells[column].textContent.trim();
      const digits = rows.filter((row) => !isNaN(number(key(row)))).length > rows.filter((row) => key(row) !== "—").length / 2;
      const order = (a, b) => {
        const [x, y] = [key(a), key(b)];
        if (x === "—" || y === "—") return (x === "—") - (y === "—"); // what nobody knows stays at the end
        return (digits ? number(x) - number(y) : x.localeCompare(y)) * (up ? 1 : -1);
      };
      for (const part of table.tBodies) part.append(...rows.filter((row) => row.parentNode === part).sort(order)); // each group in itself
    });
  });
}

const dollars = (amount) => "$" + amount.toLocaleString("en-US");

// ---- from a card to its page, and back ----

/** The picture of the clicked card has the same name as the one in the head of the page, so style.css lets it move there. */
function travel() {
  const head = document.querySelector(".show .shot > *");
  const shown = () => document.querySelector(".show.live canvas") ?? head;
  const card = (address) => {
    const file = address?.match(/([\w-]+\.html)(?:[?#]|$)/)?.[1];
    return file && document.querySelector(`.card:has(h3 a:is([href="${file}"], [href$="/${file}"])) .shot > *`);
  };
  let named; // the picture of a card that has the name now
  const name = (picture) => {
    if (named) named.style.viewTransitionName = "";
    if (head) shown().style.viewTransitionName = picture ? "none" : "";
    if (picture) picture.style.viewTransitionName = "shot";
    named = picture;
  };
  addEventListener("pageswap", ({ viewTransition, activation }) => {
    const back = head && activation?.navigationType === "traverse"; // not by a click on a card
    const address = activation?.entry?.url;
    const deeper = address?.includes("#"); // to a model further down on its page, whose picture is not the one in the head
    name(viewTransition && !back && !deeper ? card(address) : null);
  });
  addEventListener("pagereveal", ({ viewTransition }) => {
    name(null); // the browser may have kept the page as it was left
    if (!viewTransition || head) return;
    const picture = card(window.navigation?.activation?.from?.url);
    const place = picture?.getBoundingClientRect();
    if (!place?.width || place.bottom < 0 || place.top > innerHeight) return;
    name(picture);
    viewTransition.finished.finally(() => name(null));
  });
}

// ---- the 3D stage: arm.js and what it needs come when the picture is in view and the page has nothing else to do ----

function stage() {
  const show = document.querySelector(".show[data-stage]");
  if (!show) return;
  const files = Object.fromEntries(Object.entries(JSON.parse(show.dataset.stage)).map(([name, file]) => [name, new URL(root + file, location).href]));
  const failed = () => {
    show.classList.remove("live"); // the picture is still there
    for (const part of show.querySelectorAll("canvas, .joints, .how")) part.remove();
  };
  const load = () => import(files.script).then((script) => script.default(show, { ...files, failed })).catch(failed);
  const watch = new IntersectionObserver((entries) => {
    if (!entries.at(-1).isIntersecting) return;
    watch.disconnect();
    if (window.requestIdleCallback) requestIdleCallback(load, { timeout: 3000 });
    else setTimeout(load, 300);
  });
  const start = () => watch.observe(show.querySelector(".shot"));
  if (document.readyState === "complete") start();
  else addEventListener("load", start, { once: true });
}

// ---- a heading that went to another page: its old address leads there. The list is made from tools/moved.yaml ----

function movedHeadings() {
  const list = document.querySelector("#moved");
  if (!list) return;
  const moved = JSON.parse(list.textContent);
  const go = () => {
    const place = moved[location.hash.slice(1)];
    if (place) location.replace(place);
  };
  addEventListener("hashchange", go);
  go();
}

// ---- how often a page is opened, to see which pages help. GoatCounter gets the page's address and title and where the visitor came from. It sets no cookie
// and keeps nothing on who it was: https://www.goatcounter.com/help/privacy. Only the published site is counted, not a copy on somebody's computer ----

function count() {
  if (location.host !== "robotics-wiki.jewelnath.dev" || navigator.webdriver) return;
  const address = location.pathname.replace(/index\.html$/, "");
  const from = document.referrer.startsWith(location.origin) ? "" : document.referrer;
  const size = [screen.width, screen.height, devicePixelRatio].join();
  navigator.sendBeacon(`https://robotics-wiki.goatcounter.com/count?${new URLSearchParams({ p: address, t: document.title.replace(" | Robotics Wiki", ""), r: from, s: size })}`);
}

// ---- a word to whoever keeps the wiki: the button in the foot opens a box. The server at jewelnath.dev keeps the words with the address and title of the page,
// and nobody's name. Without this script the button leads to GitHub, and so does the box when that server does not answer ----

function tell() {
  const link = document.querySelector(".tell a");
  const box = make("dialog", { className: "note", ariaLabel: "Tell us about this page" });
  box.innerHTML = `<form><label>What is wrong on this page, or not clear?<textarea rows="4" maxlength="1000" required></textarea></label>
<input name="more" tabindex="-1" autocomplete="off" aria-hidden="true"><p role="status"></p><div><button class="do">Send</button><button type="button">Close</button></div></form>`;
  const [form, field, trap, said, go, leave] = ["form", "textarea", "input", "p", "button", "[type=button]"].map((one) => box.querySelector(one));
  document.body.append(box);
  const send = () =>
    fetch("https://jewelnath.dev/api/feedback", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ page: location.pathname + location.hash, title: document.title.replace(" | Robotics Wiki", ""), words: field.value, more: trap.value, screen: `${innerWidth}x${innerHeight}` }),
    }).then((answer) => answer.ok, () => false);

  link.setAttribute("role", "button");
  link.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return; // to GitHub, in a new tab
    event.preventDefault();
    box.classList.remove("sent");
    said.textContent = "";
    box.showModal();
    field.focus();
  });
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (!field.value.trim()) return;
    go.disabled = true;
    const arrived = await send();
    go.disabled = false;
    if (!arrived) return said.replaceChildren("It did not get through. Try again in a moment, or ", make("a", { href: link.href, textContent: "write it on GitHub" }), ".");
    field.value = "";
    said.textContent = "It has arrived. Thank you!";
    box.classList.add("sent");
    leave.focus();
  });
  leave.addEventListener("click", () => box.close());
  box.addEventListener("click", (event) => event.target === box && box.close());
  box.addEventListener("keydown", (event) => event.stopPropagation()); // "/" is a letter here, and Escape closes only the box
}

movedHeadings();
sections();
stage();
travel();
search();
sources();
contents();
ticks();
copyButtons();
sideways();
growBars();
tell();
for (const table of document.querySelectorAll(".wide table")) if (table.rows.length > 6) sortable(table); // the lists
count();
