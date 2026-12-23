// Every page works without this script. It adds the search, the copy buttons, the filters over the list of robots and the board
// on the front page.
const root = document.body.dataset.root;

function make(tag, properties = {}, ...children) {
  const element = Object.assign(document.createElement(tag), properties);
  element.append(...children);
  return element;
}

let entries;
const load = () => (entries ??= fetch(root + "search.json").then((answer) => answer.json()));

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
  form.hidden = false;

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
    if (event.key === "Escape") show(false);
    if (box.hidden) return;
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

function scrollableTables() {
  for (const frame of document.querySelectorAll(".table")) if (frame.scrollWidth > frame.clientWidth) frame.tabIndex = 0;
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
      const rows = [...table.tBodies[0].rows];
      const key = (row) => row.cells[column].textContent.trim();
      const digits = rows.filter((row) => !isNaN(number(key(row)))).length > rows.filter((row) => key(row) !== "—").length / 2;
      const order = (a, b) => {
        const [x, y] = [key(a), key(b)];
        if (x === "—" || y === "—") return (x === "—") - (y === "—"); // what nobody knows stays at the end
        return (digits ? number(x) - number(y) : x.localeCompare(y)) * (up ? 1 : -1);
      };
      table.tBodies[0].append(...rows.sort(order));
    });
  });
}

// ---- the filters over the list of robots ----

async function robotFilters() {
  if (!/\/wiki\/robots\/$/.test(document.body.dataset.page)) return;
  const table = document.querySelector("table:has(td:nth-child(10))");
  const about = new Map((await load()).filter((entry) => entry.robot).map((entry) => [entry.url.split("/").pop(), entry.robot]));
  const rows = [...table.tBodies[0].rows].map((row) => [row, about.get(row.querySelector("a").getAttribute("href"))]);
  const values = (key) => [...new Set([...about.values()].flatMap((robot) => robot[key]))].filter(Boolean).sort();

  const choice = (name, label, options) => {
    const select = make("select", { name }, make("option", { value: "", textContent: "any" }));
    for (const value of options) select.append(make("option", { value, textContent: value.replaceAll("-", " ") }));
    return make("label", {}, label, select);
  };
  const form = make(
    "form",
    { className: "filters" },
    choice("category", "Kind", values("category")),
    choice("arms", "Arms", ["1", "2"]),
    choice("drive", "Moves by", values("drive")),
    make("label", {}, "Costs at most, $", make("input", { type: "number", name: "max", min: 0, step: 50, inputMode: "numeric" })),
    make("label", { className: "tick" }, make("input", { type: "checkbox", name: "build", value: "1" }), "To build, not to buy"),
    make("label", { className: "tick" }, make("input", { type: "checkbox", name: "open", value: "1" }), "Fully open"),
    make("output"),
  );
  for (const [name, value] of new URLSearchParams(location.search)) {
    const control = form.elements[name];
    if (control?.type === "checkbox") control.checked = value === "1";
    else if (control) control.value = value;
  }
  const apply = () => {
    const wanted = Object.fromEntries([...new FormData(form)].filter(([, value]) => value));
    let shown = 0;
    for (const [row, robot] of rows) {
      const fits =
        (!wanted.category || robot.category === wanted.category) &&
        (!wanted.arms || robot.arms.includes(wanted.arms)) &&
        (!wanted.drive || robot.drive.includes(wanted.drive)) &&
        (!wanted.max || (robot.usd !== null && robot.usd <= Number(wanted.max))) &&
        (!wanted.build || robot.build) &&
        (!wanted.open || robot.openness === "full");
      row.hidden = !fits;
      shown += fits;
    }
    form.querySelector("output").textContent = `${shown} of ${rows.length} robots`;
    const query = new URLSearchParams(wanted).toString();
    history.replaceState(null, "", (query ? `?${query}` : location.pathname) + location.hash);
  };
  form.addEventListener("input", apply);
  form.addEventListener("submit", (event) => event.preventDefault());
  table.closest(".table").before(form);
  apply();
}

// ---- the board on the front page ----

const LOWEST = Math.log10(40);
const HIGHEST = Math.log10(40000);
const THUMB = 28; // the slider's handle in style.css; the scale starts and ends at its centre
const svg = (tag, attributes = {}) => {
  const element = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [name, value] of Object.entries(attributes)) element.setAttribute(name, value);
  return element;
};
const dollars = (amount) => "$" + amount.toLocaleString("en-US");
const round = (amount) => {
  const step = 10 ** (Math.floor(Math.log10(amount)) - 1);
  return Math.round(amount / step) * step;
};

function board() {
  const data = document.querySelector(".board script");
  if (!data) return;
  const robots = JSON.parse(data.textContent);
  const plot = document.querySelector(".plot");
  const slider = document.querySelector("#money");
  const tip = make("div", { className: "tip", hidden: true });
  let pads = [];
  let limit;

  const point = (pad) => {
    for (const other of pads) other.link.classList.toggle("hot", other === pad);
    tip.hidden = !pad;
    if (!pad) return;
    tip.replaceChildren(make("strong", { textContent: pad.robot.cost }), pad.robot.name, make("br"), pad.robot.about);
    const half = tip.offsetWidth / 2;
    tip.style.left = `${Math.min(Math.max(pad.x, half), plot.clientWidth - half)}px`;
    tip.style.top = `${pad.y}px`;
  };

  const draw = () => {
    const width = plot.clientWidth;
    const radius = width > 700 ? 9 : 6.5;
    const place = (usd) => THUMB / 2 + ((Math.log10(usd) - LOWEST) / (HIGHEST - LOWEST)) * (width - THUMB);
    const ends = []; // the last pad of each row
    pads = robots.map((robot) => {
      const x = place(robot.usd);
      let row = ends.findIndex((end) => x - end >= 2 * radius + 4);
      if (row < 0) row = ends.length;
      ends[row] = x;
      return { robot, x, row };
    });
    const base = ends.length * (2 * radius + 4) + 20;
    const ticks = width > 700 ? [50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000] : [50, 200, 1000, 5000, 20000];
    const picture = svg("svg", { height: base + 46, role: "group", "aria-label": `${robots.length} robots by what they cost to build` });
    picture.append(svg("line", { class: "axis", x1: THUMB / 2, x2: width - THUMB / 2, y1: base, y2: base }));
    for (const tick of ticks) {
      const text = svg("text", { x: place(tick), y: base + 40, "text-anchor": "middle" });
      text.textContent = dollars(tick);
      picture.append(text);
    }
    limit = svg("line", { class: "limit", y1: 0, y2: base });
    picture.append(limit);
    for (const pad of pads) {
      pad.y = base - radius - 18 - pad.row * (2 * radius + 4);
      pad.link = svg("a", { href: root + pad.robot.url, tabindex: "-1", "aria-label": `${pad.robot.name}, ${pad.robot.cost}` });
      pad.link.append(svg("circle", { cx: pad.x, cy: pad.y, r: radius }));
      pad.link.addEventListener("focus", () => point(pad));
      pad.link.addEventListener("blur", () => point(null));
      picture.append(pad.link);
    }
    pads[0].link.setAttribute("tabindex", "0");
    const nearest = (event) => {
      const frame = picture.getBoundingClientRect();
      const far = (pad) => Math.hypot(pad.x - (event.clientX - frame.left), pad.y - (event.clientY - frame.top));
      const pad = pads.reduce((a, b) => (far(a) < far(b) ? a : b));
      return far(pad) < 26 ? pad : null;
    };
    picture.addEventListener("pointermove", (event) => {
      const pad = nearest(event);
      point(pad);
      picture.style.cursor = pad ? "pointer" : "";
    });
    picture.addEventListener("pointerleave", () => point(null));
    picture.addEventListener("click", (event) => {
      const pad = nearest(event);
      if (pad && !event.target.closest("a")) location.href = root + pad.robot.url;
    });
    picture.addEventListener("keydown", (event) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
      if (!step) return;
      event.preventDefault();
      const now = pads.findIndex((pad) => pad.link === document.activeElement);
      const next = pads[(now + step + pads.length) % pads.length];
      pads[now]?.link.setAttribute("tabindex", "-1");
      next.link.setAttribute("tabindex", "0");
      next.link.focus();
    });
    plot.replaceChildren(picture, tip);
    spend();
  };

  const spend = () => {
    const budget = round(10 ** slider.value);
    const within = pads.filter((pad) => pad.robot.usd <= budget);
    for (const pad of pads) pad.link.classList.toggle("in", pad.robot.usd <= budget);
    const x = THUMB / 2 + ((slider.value - LOWEST) / (HIGHEST - LOWEST)) * (plot.clientWidth - THUMB);
    limit.setAttribute("x1", x);
    limit.setAttribute("x2", x);
    document.querySelector("#budget").textContent = dollars(budget);
    slider.setAttribute("aria-valuetext", dollars(budget));
    const count = within.length === 1 ? "1 robot" : `${within.length} robots`;
    document.querySelector(".count").textContent = within.length ? `${count} in the wiki can be built for this. ${within.length > 6 ? "The six closest to your budget:" : ""}` : "No robot in the wiki can be built for so little yet.";
    document.querySelector(".picks").replaceChildren(
      ...within.slice(-6).reverse().map(({ robot }) =>
        make("li", {}, make("a", { href: root + robot.url, textContent: robot.name }), make("span", { textContent: [robot.cost, robot.about].filter(Boolean).join(", ") })),
      ),
    );
    const all = document.querySelector(".board .all");
    all.href = `${root}wiki/robots/index.html?` + new URLSearchParams({ max: budget, build: 1 });
    all.textContent = within.length > 6 ? `All ${count} in one table` : "The table of all robots";
  };

  slider.addEventListener("input", spend);
  let last = plot.clientWidth;
  new ResizeObserver(() => {
    if (plot.clientWidth === last) return;
    last = plot.clientWidth;
    draw();
  }).observe(plot);
  draw();
}

search();
copyButtons();
scrollableTables();
if (!document.querySelector(".board")) {
  for (const table of document.querySelectorAll(".wide table")) if (table.rows.length > 6) sortable(table); // the lists
}
robotFilters();
board();
