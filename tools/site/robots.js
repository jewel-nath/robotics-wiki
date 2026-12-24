// The list of robots: filters, order, the table as a second view, and the comparison. The builder writes every card and row into the page.
// Runs after site.js, whose make() and dollars() it uses.
{
  const list = document.querySelector(".listing");
  const form = list.querySelector(".filters");
  const types = [...form.querySelectorAll("[data-type]")];
  const slider = form.elements.max;
  const status = form.querySelector("[role=status]");
  const clear = form.querySelector(".clear");
  const unfold = form.querySelector(".unfold");
  const none = list.querySelector(".none");
  const cards = list.querySelector(".cards");
  const body = list.querySelector(".in-table tbody");
  const tray = document.querySelector(".tray");
  const box = document.querySelector("dialog.compare");
  const still = matchMedia("(prefers-reduced-motion: reduce)");

  const robots = JSON.parse(document.querySelector("#robot-data").textContent); // the cheapest first, as the cards stand in the page
  const rows = new Map([...body.rows].map((row) => [row.querySelector("a").getAttribute("href"), row]));
  for (const robot of robots) {
    robot.card = document.getElementById(robot.id);
    robot.row = rows.get(`${robot.id}.html`);
    robot.name = robot.card.querySelector("h3").textContent;
    robot.pick = robot.card.querySelector(".pick input");
  }
  const byId = new Map(robots.map((robot) => [robot.id, robot]));

  // ---- the address ----

  const START = { type: "", max: null, arms: "", drive: "", hard: "", build: false, open: false, sort: "price", view: "cards" };
  const KNOBS = ["max", "arms", "drive", "hard", "build", "open"]; // behind one button on a phone
  const state = { ...START };
  const picked = new Set(); // the boxes that are ticked
  let shown = []; // the robots that the window compares, or none

  function read() {
    const query = new URLSearchParams(location.search);
    const known = types.map((button) => button.dataset.type).filter(Boolean);
    const old = types.filter((button) => button.dataset.was && button.dataset.was === query.get("category"));
    const asked = (query.get("type") ?? "").split(",").filter((word) => known.includes(word));
    Object.assign(state, START, { type: (asked.length ? asked : old.map((button) => button.dataset.type)).join() });
    for (const name of ["arms", "drive", "hard", "sort"]) {
      const value = query.get(name);
      if (value && [...form.elements[name].options].some((option) => option.value === value)) state[name] = value;
    }
    state.max = Number(query.get("max")) > 0 && Number.isFinite(Number(query.get("max"))) ? Number(query.get("max")) : null;
    for (const name of ["build", "open"]) state[name] = query.get(name) === "1";
    if (query.get("view") === "table") state.view = "table";
    shown = [...new Set((query.get("compare") ?? "").split(","))].filter((id) => byId.has(id)).slice(0, 3);
    if (shown.length) {
      picked.clear();
      for (const id of shown) picked.add(id);
    }
    if (shown.length < 2) shown = [];
  }

  function address() {
    const query = Object.entries(state).filter(([name, value]) => value !== START[name]);
    if (shown.length) query.push(["compare", shown.join()]);
    const text = query.map(([name, value]) => `${name}=${value === true ? 1 : encodeURIComponent(value).replaceAll("%2C", ",")}`).join("&");
    return location.pathname + (text ? `?${text}` : "");
  }

  /** `last` is what was changed. While it is the slider again and again, all of its steps are one step back. */
  function remember(last) {
    const again = last === "max" && history.state?.last === "max";
    history[again ? "replaceState" : "pushState"]({ last, picked: [...picked] }, "", address());
  }

  // ---- filters and order ----

  const low = Math.log(slider.dataset.low);
  const high = Math.log(slider.dataset.high);
  const END = Number(slider.max); // "any price"; the dearest robot stands one step before
  const worth = (step) => (step >= END ? null : Math.max(slider.dataset.low, tidy(Math.exp(low + ((high - low) * step) / (END - 1)))));
  const stepOf = (usd) => (usd === null ? END : Math.min(END - 1, Math.max(0, Math.round(((Math.log(usd) - low) / (high - low)) * (END - 1)))));

  function tidy(usd) {
    const unit = 10 ** Math.max(0, Math.floor(Math.log10(usd)) - 1);
    return Math.round(usd / unit) * unit;
  }

  const fits = (robot) =>
    (!state.type || state.type.split(",").some((word) => robot.types.includes(word))) &&
    (state.max === null || (robot.usd !== null && robot.usd <= state.max)) &&
    (!state.arms || robot.arms.includes(state.arms)) &&
    (!state.drive || robot.drive.includes(state.drive)) &&
    (!state.hard || (robot.hard !== null && robot.hard <= state.hard)) &&
    (!state.build || robot.build) &&
    (!state.open || robot.open);

  const ORDER = {
    price: () => 0, // as they stand in the page
    name: (a, b) => a.name.localeCompare(b.name, "en", { sensitivity: "base" }),
    newest: (a, b) => (b.year ?? 0) - (a.year ?? 0),
  };
  let order; // in which the cards and rows stand now

  function sort() {
    if (order === state.sort) return;
    order = state.sort;
    const sorted = robots.toSorted(ORDER[order]);
    cards.append(...sorted.map((robot) => robot.card));
    body.append(...sorted.map((robot) => robot.row));
    for (const head of list.querySelectorAll("[aria-sort]")) head.removeAttribute("aria-sort");
  }

  function draw() {
    const chosen = state.type.split(",");
    for (const button of types) button.setAttribute("aria-pressed", chosen.includes(button.dataset.type));
    for (const name of ["arms", "drive", "hard", "sort"]) form.elements[name].value = state[name];
    for (const name of ["build", "open"]) form.elements[name].checked = state[name];
    const budget = state.max === null ? "any price" : dollars(state.max);
    if (worth(slider.value) !== state.max) slider.value = stepOf(state.max);
    slider.style.setProperty("--at", `${(100 * slider.value) / END}%`);
    slider.setAttribute("aria-valuetext", budget);
    form.querySelector("output").textContent = budget;

    let count = 0;
    for (const robot of robots) {
      const fit = fits(robot);
      robot.card.hidden = robot.row.hidden = !fit;
      count += fit;
    }
    sort();
    list.dataset.view = state.view;
    for (const button of form.querySelectorAll("[data-view]")) button.setAttribute("aria-pressed", button.dataset.view === state.view);
    const words = count ? `${count} of ${robots.length} robots` : "No robot fits";
    if (status.textContent !== words) status.textContent = words;
    none.hidden = count > 0;
    const on = KNOBS.filter((name) => state[name] !== START[name]).length;
    unfold.textContent = on ? `Filters, ${on} on` : "Filters";
    clear.hidden = !(on || state.type) || !count;
  }

  /** Draws the list anew, and lets each card in sight move from its old place to the new one. */
  function move() {
    if (still.matches || state.view === "table") return draw();
    const seen = (place) => place.width && place.bottom > 0 && place.top < innerHeight;
    const before = new Map(robots.map(({ card }) => [card, card.getBoundingClientRect()]));
    draw();
    for (const [card, from] of before) {
      const to = card.getBoundingClientRect();
      const [x, y] = [from.left - to.left, from.top - to.top];
      if (!from.width || !to.width || !(x || y) || !(seen(from) || seen(to))) continue;
      card.animate([{ translate: `${x}px ${y}px` }, { translate: "0 0" }], { duration: 280, easing: "cubic-bezier(.2, .8, .2, 1)" });
    }
  }

  let wait; // until the slider rests: a browser refuses hundreds of new addresses in a few seconds

  function settle() {
    if (wait) remember("max");
    wait = clearTimeout(wait);
  }

  function change(what) {
    move();
    if (what === "max") {
      clearTimeout(wait);
      wait = setTimeout(settle, 250);
    } else {
      remember(what);
    }
  }

  form.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (!button) return;
    settle();
    const { type, view } = button.dataset;
    if (type !== undefined) state.type = type === state.type ? "" : type;
    else if (view) state.view = view;
    else if (button === unfold) return unfold.setAttribute("aria-expanded", unfold.getAttribute("aria-expanded") !== "true");
    else return;
    change();
  });
  form.addEventListener("input", ({ target }) => {
    if (target !== slider) return;
    state.max = worth(slider.value);
    draw();
  });
  form.addEventListener("change", ({ target }) => {
    if (target !== slider) {
      settle();
      state[target.name] = target.type === "checkbox" ? target.checked : target.value;
    }
    change(target.name);
  });
  form.addEventListener("submit", (event) => event.preventDefault());
  for (const button of list.querySelectorAll(".clear")) {
    button.addEventListener("click", () => {
      settle();
      Object.assign(state, START, { sort: state.sort, view: state.view });
      change();
      types[0].focus({ preventScroll: true }); // the pressed button is gone
    });
  }

  // ---- compare ----

  function drawTray(words) {
    tray.hidden = !picked.size;
    for (const robot of robots) robot.pick.checked = picked.has(robot.id);
    tray.querySelector("p").textContent = words ?? [...picked].map((id) => byId.get(id).name).join(", ");
    const button = tray.querySelector(".do");
    button.disabled = picked.size < 2;
    button.textContent = picked.size < 2 ? "Pick one more" : `Compare ${picked.size} robots`;
  }

  /** The ticked boxes stay with this entry of the history, for whoever opens a robot and comes back. */
  const keepPicked = () => history.replaceState({ ...history.state, picked: [...picked] }, "");

  cards.addEventListener("change", ({ target }) => {
    const full = target.checked && picked.size === 3;
    if (!full) picked[target.checked ? "add" : "delete"](target.value);
    drawTray(full ? "Three at most. Take one off first." : undefined);
    keepPicked();
  });
  tray.querySelector(".drop").addEventListener("click", () => {
    const last = byId.get([...picked].at(-1));
    picked.clear();
    drawTray();
    keepPicked();
    last.pick.focus({ preventScroll: true });
  });

  function drawWindow() {
    if (!shown.length) return box.open && box.close();
    const chosen = shown.map((id) => byId.get(id));
    const cell = (tag, role, ...inside) => {
      const made = make(tag, {}, ...inside);
      made.setAttribute("role", role); // on a phone the rows are grids, and some browsers then forget that this is a table
      return made;
    };
    const row = (...cells) => cell("tr", "row", ...cells);
    const heads = chosen.map((robot) => {
      const picture = robot.card.querySelector(".shot").cloneNode(true);
      picture.querySelector("img")?.removeAttribute("loading");
      return cell("th", "columnheader", picture, make("a", { href: `${robot.id}.html`, textContent: robot.name }));
    });
    const lines = Object.keys(chosen[0].facts).map((name) => {
      const values = chosen.map((robot) => robot.facts[name] || `<i>${name === "Moves by" ? "Stands still, or not known" : "Not known"}</i>`);
      const line = row(cell("th", "rowheader", name), ...values.map((value) => Object.assign(cell("td", "cell"), { innerHTML: value })));
      line.classList.toggle("same", values.every((value) => value === values[0]));
      return line;
    });
    const table = cell("table", "table", cell("thead", "rowgroup", row(cell("td", "cell"), ...heads)), cell("tbody", "rowgroup", ...lines));
    table.style.setProperty("--robots", chosen.length);
    const note = make("p", { textContent: "What is the same for all of them is grey." });
    box.querySelector(".sides").replaceChildren(note, table);
    if (!box.open) box.showModal();
    box.scrollTop = 0;
  }

  tray.querySelector(".do").addEventListener("click", () => {
    settle();
    shown = [...picked];
    history.pushState({ picked: shown, opened: true }, "", address());
    drawWindow();
  });
  box.addEventListener("click", (event) => (event.target === box || event.target.closest(".close")) && box.close());
  box.addEventListener("close", () => {
    if (!shown.length) return; // the back button closed it
    shown = [];
    if (history.state?.opened) history.back();
    else history.replaceState({ picked: [...picked] }, "", address());
  });

  addEventListener("popstate", () => {
    wait = clearTimeout(wait);
    read();
    move();
    drawTray();
    drawWindow();
  });

  // The picture of the card grows into the one on the robot's page, once style.css asks for `@view-transition` and that page names its picture.
  addEventListener("pageswap", ({ viewTransition, activation }) => {
    const card = viewTransition && byId.get(activation.entry?.url?.match(/([\w-]+)\.html/)?.[1])?.card;
    const picture = card?.querySelector(".shot > *");
    if (!picture) return;
    picture.style.viewTransitionName = "shot";
    viewTransition.finished.finally(() => (picture.style.viewTransitionName = ""));
  });

  for (const id of history.state?.picked ?? []) if (byId.has(id)) picked.add(id);
  read();
  draw();
  drawTray();
  drawWindow();
}
