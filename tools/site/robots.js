// The list of robots: what listing.js filters and sorts them by, and the comparison in a window. Runs after site.js, whose make() it uses.
{
  const robots = JSON.parse(document.querySelector("#robot-data").textContent); // the cheapest first, as the cards stand in the page
  const cards = document.querySelector(".cards");
  const tray = document.querySelector(".tray");
  const box = document.querySelector("dialog.compare");

  const rows = new Map([...document.querySelector(".in-table tbody").rows].map((row) => [row.querySelector("a").getAttribute("href"), row]));
  for (const robot of robots) {
    robot.card = document.getElementById(robot.id);
    robot.row = rows.get(`${robot.id}.html`);
    robot.name = robot.card.querySelector("h3").textContent;
    robot.pick = robot.card.querySelector(".pick input");
  }
  const byId = new Map(robots.map((robot) => [robot.id, robot]));
  const picked = new Set(); // the boxes that are ticked
  let shown = []; // the robots that the window compares, or none

  const { address, settle } = listing({
    things: robots,
    noun: "robot",
    group: "type",
    start: { type: "", max: null, arms: "", drive: "", hard: "", build: false, open: false, sort: "price", view: "cards" },
    fits: (robot, state) =>
      (!state.type || state.type.split(",").some((word) => robot.types.includes(word))) &&
      (state.max === null || (robot.usd !== null && robot.usd <= state.max)) &&
      (!state.arms || robot.arms.includes(state.arms)) &&
      (!state.drive || robot.drive.includes(state.drive)) &&
      (!state.hard || (robot.hard !== null && robot.hard <= state.hard)) &&
      (!state.build || robot.build) &&
      (!state.open || robot.open),
    orders: { price: byPrice, name: byName, newest: (a, b) => (b.year ?? 0) - (a.year ?? 0) },
    old: (query) => {
      const was = [...document.querySelectorAll("[data-was]")].filter((button) => button.dataset.was && button.dataset.was === query.get("category"));
      return { type: was.map((button) => button.dataset.choice).join() };
    },
    more: () => (shown.length ? [["compare", shown.join()]] : []),
    kept: () => ({ picked: [...picked] }),
    back: compare,
  });

  // ---- compare ----

  /** Shows the robots that the address asks to compare. */
  function compare() {
    const asked = new URLSearchParams(location.search).get("compare") ?? "";
    shown = [...new Set(asked.split(","))].filter((id) => byId.has(id)).slice(0, 3);
    if (shown.length) {
      picked.clear();
      for (const id of shown) picked.add(id);
    }
    if (shown.length < 2) shown = [];
    drawTray();
    drawWindow();
  }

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
    const ticked = last();
    picked.clear();
    drawTray();
    keepPicked();
    ticked.focus({ preventScroll: true });
  });

  // The tray stands after all cards in the page. For the keyboard it comes right after the box that was ticked last, and leads back there.
  const last = () => byId.get([...picked].at(-1))?.pick;
  const inTray = () => [...tray.querySelectorAll("button:enabled")];
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Tab" || !picked.size) return;
    const from = event.target;
    let to;
    if (from === last() && !event.shiftKey) to = inTray()[0];
    else if (from === inTray().at(event.shiftKey ? 0 : -1)) {
      const stops = [...cards.querySelectorAll("a, input")].filter((stop) => stop.checkVisibility());
      to = event.shiftKey ? last() : stops[stops.indexOf(last()) + 1];
    }
    if (!to?.checkVisibility()) return;
    event.preventDefault();
    to.focus();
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

  for (const id of history.state?.picked ?? []) if (byId.has(id)) picked.add(id);
  compare();
}
