// Every page works without this script. It adds the panel under the bar, the search, the sources on hover, the mark in the contents, the copy buttons
// and the bars behind prices. The front page and the list of robots have a script of their own, home.js and robots.js.
const root = document.body.dataset.root;

function make(tag, properties = {}, ...children) {
  const element = Object.assign(document.createElement(tag), properties);
  element.append(...children);
  return element;
}

let entries;
const load = () => (entries ??= fetch(root + "search.json").then((answer) => answer.json()));

// ---- the bar: a panel that shows what is inside a section, and the same as a menu over the whole screen on a narrow one ----

function sections() {
  const bar = document.querySelector(".bar");
  const menu = bar.querySelector(".menu");
  const links = [...bar.querySelectorAll("nav a")];
  const rest = document.querySelectorAll(".skip, main, footer");
  const narrow = matchMedia("(max-width: 1179.98px)"); // as in style.css
  const hint = make("p", { id: "panel-hint", className: "hint", textContent: "Arrow down goes in, Esc closes." });
  const panel = make("div", { id: "panel", className: "panel", hidden: true });
  bar.append(panel);
  let filled;
  let wait;
  let shown = null; // the link whose section the panel shows

  const fill = async () => {
    const answer = await fetch(`${root}panel.html?${document.body.dataset.panel}`);
    if (!answer.ok) throw new Error(answer.status);
    panel.innerHTML = (await answer.text()).replace(/ (href|src)="/g, `$&${root}`); // before the browser asks for a picture at the wrong address
    panel.append(hint);
  };
  const load = () => (filled ??= fill().catch(() => (filled = undefined))); // the next try may work
  const part = (link) => [...panel.querySelectorAll("details")].find((one) => new URL(root + one.dataset.section, location).href === link.href);

  const close = () => {
    clearTimeout(wait);
    shown = null;
    panel.hidden = true;
    for (const link of links) link.setAttribute("aria-expanded", false);
    menu.setAttribute("aria-expanded", false);
    menu.textContent = "Menu";
    document.documentElement.classList.remove("held");
    for (const element of rest) element.inert = false;
  };
  const open = async (link, byKey) => {
    clearTimeout(wait);
    shown = link;
    await load();
    const chosen = part(link);
    if (shown !== link || !chosen || narrow.matches) return;
    for (const one of panel.querySelectorAll("details")) one.open = one === chosen;
    for (const other of links) other.setAttribute("aria-expanded", other === link);
    hint.hidden = !byKey;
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
    hint.hidden = true;
    panel.hidden = false;
    await load();
    if (!panel.querySelector("details")) return panel.replaceChildren(...links.map((link) => make("a", { className: "go", href: link.href, textContent: link.textContent })));
    const here = links.find((link) => link.hasAttribute("aria-current"));
    if (here) part(here)?.classList.add("here");
    const first = here ?? links[0];
    for (const one of panel.querySelectorAll("details")) one.open = one === part(first);
  };

  for (const link of links) {
    link.setAttribute("aria-expanded", false);
    link.setAttribute("aria-controls", "panel");
    link.setAttribute("aria-describedby", "panel-hint");
  }
  menu.addEventListener("click", () => (menu.getAttribute("aria-expanded") === "true" ? close() : openMenu()));
  menu.addEventListener("pointerenter", load);
  menu.addEventListener("focus", load);
  narrow.addEventListener("change", close);

  // The pointer. A finger has no hover: its tap opens the section's list.
  bar.addEventListener("pointerover", (event) => {
    if (event.pointerType === "touch" || narrow.matches) return;
    load();
    const link = event.target.closest("nav a");
    if (link) link === shown ? clearTimeout(wait) : later(() => open(link), 120);
    else if (panel.contains(event.target)) clearTimeout(wait);
    else leave();
  });
  const leave = () => {
    if (!narrow.matches) later(() => panel.contains(document.activeElement) || close(), 220);
  };
  bar.addEventListener("pointerleave", leave);
  panel.addEventListener("click", (event) => event.target.closest("a") && close());

  // The keyboard. Tab goes from section to section, so that nobody has to pass every link of every panel; arrow down goes in.
  bar.addEventListener("focusin", (event) => {
    const link = event.target.closest("nav a");
    if (link?.matches(":focus-visible")) open(link, true);
  });
  bar.addEventListener("focusout", (event) => {
    if (shown && event.relatedTarget && !event.relatedTarget.closest(".bar nav, .panel")) close();
  });
  bar.addEventListener("keydown", async (event) => {
    if (narrow.matches) return;
    const link = event.target.closest("nav a");
    if (link && event.key === "ArrowDown") {
      event.preventDefault();
      await open(link, true);
      part(link)?.querySelector("li a").focus();
    } else if (shown && event.key === "Tab" && panel.contains(event.target)) {
      const inside = [...part(shown).querySelectorAll("li a")];
      const next = event.shiftKey ? shown : (links[links.indexOf(shown) + 1] ?? bar.querySelector(".search input"));
      if (event.target !== inside.at(event.shiftKey ? 0 : -1)) return;
      event.preventDefault();
      next.focus();
    }
  });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape") return;
    const back = narrow.matches ? menu : shown;
    const inside = panel.contains(document.activeElement) || (narrow.matches && !panel.hidden);
    if (inside) back?.focus();
    close();
  });
}

// ---- search ----

const flat = (text) => text.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, " ").trim();
const tight = (text) => flat(text).replaceAll(" ", "");

function points(entry, word) {
  const title = flat(entry.title);
  let sum = 0;
  if (title === word || tight(entry.title) === word) sum += 40;
  if (title.split(" ").includes(word)) sum += 14;
  else if (title.includes(word) || tight(entry.title).includes(word)) sum += 8;
  if (flat(entry.words).includes(word)) sum += 5;
  if (flat(entry.about).includes(word)) sum += 3;
  if (flat(entry.part).includes(word)) sum += 2;
  return sum;
}

function find(all, question) {
  const words = flat(question).split(" ").filter(Boolean);
  const joined = tight(question);
  return all
    .map((entry) => {
      const each = words.map((word) => points(entry, word));
      const whole = words.length > 1 && tight(entry.title).includes(joined) ? 30 : 0;
      return { entry, hits: each.filter(Boolean).length, sum: each.reduce((a, b) => a + b, whole) };
    })
    .filter((found) => found.hits)
    .sort((a, b) => b.hits - a.hits || b.sum - a.sum)
    .filter((found, _, list) => found.hits === list[0].hits)
    .slice(0, 9)
    .map((found) => found.entry);
}

function search() {
  const form = document.querySelector(".search");
  const input = form.querySelector("input");
  const box = form.querySelector("#found");
  let chosen = -1;

  const show = (open) => {
    box.hidden = !open;
    input.setAttribute("aria-expanded", open);
  };
  const choose = (number) => {
    const rows = [...box.children];
    chosen = (number + rows.length) % rows.length;
    rows.forEach((row, index) => row.setAttribute("aria-selected", index === chosen));
    rows[chosen].scrollIntoView({ block: "nearest" });
    input.setAttribute("aria-activedescendant", rows[chosen].id);
  };
  const update = async () => {
    const question = input.value.trim();
    if (!question) return show(false);
    const pages = find(await load(), question);
    if (question !== input.value.trim()) return;
    const rows = pages.map((page) =>
      make("a", { href: root + page.url }, make("strong", { textContent: page.title }), " ", make("span", { textContent: page.part }), make("small", { textContent: page.about })),
    );
    const everywhere = "https://github.com/search?type=code&q=" + encodeURIComponent("repo:jewel-nath/robotics-wiki " + question);
    rows.push(make("a", { href: everywhere, textContent: `${pages.length ? "More: search" : "No page has this in its title or headings. Search"} the full text on GitHub` }));
    rows.forEach((row, index) => {
      row.id = `found-${index}`;
      row.setAttribute("role", "option");
    });
    box.replaceChildren(...rows);
    choose(0);
    show(true);
  };

  input.addEventListener("focus", load, { once: true });
  input.addEventListener("input", update);
  input.addEventListener("focus", update);
  input.addEventListener("keydown", (event) => {
    if (box.hidden) return;
    if (event.key === "Escape") {
      event.stopPropagation(); // the menu behind stays open
      show(false);
    }
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      choose(chosen + (event.key === "ArrowDown" ? 1 : -1));
    }
  });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!box.hidden) box.children[chosen].click();
  });
  document.addEventListener("pointerdown", (event) => form.contains(event.target) || show(false));
  document.addEventListener("keydown", (event) => {
    if (event.key !== "/" || event.target.closest("input, textarea, select")) return;
    event.preventDefault();
    input.focus();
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
  const beside = matchMedia("(min-width: 1180px)"); // as in style.css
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

/** The picture of the clicked card has the same name as the one in the head of the robot's page, so style.css lets it move there. */
function travel() {
  const head = document.querySelector(".show .shot > *");
  const card = (address) => {
    const file = address?.match(/([\w-]+\.html)(?:[?#]|$)/)?.[1];
    return file && document.querySelector(`.card:has(h3 a[href="${file}"]) .shot > *`);
  };
  let named; // the picture of a card that has the name now
  const name = (picture) => {
    if (named) named.style.viewTransitionName = "";
    if (head) head.style.viewTransitionName = picture ? "none" : "";
    if (picture) picture.style.viewTransitionName = "shot";
    named = picture;
  };
  addEventListener("pageswap", ({ viewTransition, activation }) => {
    const back = head && activation?.navigationType === "traverse"; // not by a click on a card
    name(viewTransition && !back ? card(activation?.entry?.url) : null);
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

sections();
travel();
search();
sources();
contents();
copyButtons();
sideways();
growBars();
for (const table of document.querySelectorAll(".wide table")) if (table.rows.length > 6) sortable(table); // the lists
