// A list with filters: the state of its form, the address, the order, and the table as a second view. The builder writes every card and row
// into the page, and robots.js, components.js or toolbox.js says what fits. Runs after site.js, whose dollars() it uses.

/**
 * things   what the list holds, in the order of the page, each with its `card` and its table `row`. Several may share a card
 * start    the name of each filter and its value when it is off. `max`, `sort` and `view` are known here; `group` is the one with buttons.
 *          A list without a slider for the price has no `max`
 * fits     (thing, state) => whether it passes the filters
 * orders   the choices of `sort`: name => how to compare two things
 * noun     what one of the things is called
 * old      (query) => the state that an old kind of address means
 * more     () => what else belongs into the address, as pairs
 * kept     () => what an entry of the browser's history keeps besides
 * back     called when somebody goes back or forward, after the list is drawn
 */
function listing({ things, start, group, fits, orders, noun, old = () => ({}), more = () => [], kept = () => ({}), back = () => {} }) {
  const list = document.querySelector(".listing");
  const form = list.querySelector(".filters");
  const choices = [...form.querySelectorAll("[data-choice]")]; // the buttons of `group`; the first one is "all"
  const slider = form.elements.max;
  const status = form.querySelector("[role=status]");
  const clear = form.querySelector(".clear");
  const unfold = form.querySelector(".unfold"); // on a phone it opens the knobs
  const none = list.querySelector(".none");
  const cards = list.querySelector(".cards");
  const body = list.querySelector(".in-table tbody");
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const knobs = Object.keys(start).filter((name) => ![group, "sort", "view"].includes(name));
  const ticks = knobs.filter((name) => start[name] === false);
  const selects = ["sort", ...knobs.filter((name) => start[name] === "")];
  const state = { ...start };

  // ---- the address ----

  function read() {
    const query = new URLSearchParams(location.search);
    const known = choices.map((button) => button.dataset.choice).filter(Boolean);
    Object.assign(state, start, old(query));
    const asked = (query.get(group) ?? "").split(",").filter((word) => known.includes(word));
    if (asked.length) state[group] = asked.join();
    for (const name of selects) {
      const value = query.get(name);
      if (value && [...form.elements[name].options].some((option) => option.value === value)) state[name] = value;
    }
    const max = Number(query.get("max"));
    if (slider) state.max = max > 0 && Number.isFinite(max) ? max : null;
    for (const name of ticks) state[name] = query.get(name) === "1";
    if (query.get("view") === "table") state.view = "table";
  }

  function address() {
    const query = [...Object.entries(state).filter(([name, value]) => value !== start[name]), ...more()];
    const text = query.map(([name, value]) => `${name}=${value === true ? 1 : encodeURIComponent(value).replaceAll("%2C", ",")}`).join("&");
    return location.pathname + (text ? `?${text}` : "");
  }

  /** `last` is what was changed. While it is the slider again and again, all of its steps are one step back. */
  function remember(last) {
    const again = last === "max" && history.state?.last === "max";
    history[again ? "replaceState" : "pushState"]({ last, ...kept() }, "", address());
  }

  // ---- filters and order ----

  const low = Math.log(slider?.dataset.low);
  const high = Math.log(slider?.dataset.high);
  const END = Number(slider?.max); // "any price"; the dearest thing stands one step before
  const worth = (step) => (step >= END ? null : Math.max(slider.dataset.low, tidy(Math.exp(low + ((high - low) * step) / (END - 1)))));
  const stepOf = (usd) => (usd === null ? END : Math.min(END - 1, Math.max(0, Math.round(((Math.log(usd) - low) / (high - low)) * (END - 1)))));

  function tidy(usd) {
    const unit = 10 ** Math.max(0, Math.floor(Math.log10(usd)) - 1);
    return Math.round(usd / unit) * unit;
  }

  let order; // in which the cards and rows stand now

  function sort() {
    if (order === state.sort) return;
    order = state.sort;
    const sorted = things.toSorted(orders[order]);
    cards.append(...new Set(sorted.map((thing) => thing.card)));
    body.append(...sorted.map((thing) => thing.row));
    for (const head of list.querySelectorAll("[aria-sort]")) head.removeAttribute("aria-sort");
  }

  function drawSlider() {
    const budget = state.max === null ? "any price" : dollars(state.max);
    if (worth(slider.value) !== state.max) slider.value = stepOf(state.max);
    slider.style.setProperty("--at", `${(100 * slider.value) / END}%`);
    slider.setAttribute("aria-valuetext", budget);
    form.querySelector("output").textContent = budget;
  }

  function draw() {
    const chosen = state[group].split(",");
    for (const button of choices) button.setAttribute("aria-pressed", chosen.includes(button.dataset.choice));
    for (const name of selects) form.elements[name].value = state[name];
    for (const name of ticks) form.elements[name].checked = state[name];
    if (slider) drawSlider();

    const fit = things.filter((thing) => fits(thing, state));
    const shown = new Set(fit.flatMap((thing) => [thing.card, thing.row]));
    for (const { card, row } of things) {
      card.hidden = !shown.has(card);
      row.hidden = !shown.has(row);
    }
    sort();
    list.dataset.view = state.view;
    for (const button of form.querySelectorAll("[data-view]")) button.setAttribute("aria-pressed", button.dataset.view === state.view);
    const words = fit.length ? `${fit.length} of ${things.length} ${noun}s` : `No ${noun} fits`;
    if (status.textContent !== words) status.textContent = words;
    none.hidden = fit.length > 0;
    const on = knobs.filter((name) => state[name] !== start[name]).length;
    unfold.textContent = on ? `Filters, ${on} on` : "Filters";
    clear.hidden = !(on || state[group]) || !fit.length;
  }

  /** Draws the list anew, and lets each card in sight move from its old place to the new one. */
  function move() {
    if (still.matches || state.view === "table") return draw();
    const seen = (place) => place.width && place.bottom > 0 && place.top < innerHeight;
    const before = new Map(things.map(({ card }) => [card, card.getBoundingClientRect()]));
    draw();
    // a click during the last move: end that one, or the new places are measured on cards that are still under way
    for (const card of before.keys()) for (const animation of card.getAnimations()) animation.cancel();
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
    const { choice, view } = button.dataset;
    if (choice !== undefined) state[group] = choice === state[group] ? "" : choice;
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
      Object.assign(state, start, { sort: state.sort, view: state.view });
      change();
      choices[0].focus({ preventScroll: true }); // the pressed button is gone
    });
  }
  addEventListener("popstate", () => {
    wait = clearTimeout(wait);
    read();
    move();
    back();
  });

  read();
  draw();
  return { address, settle };
}

const byPrice = () => 0; // as they stand in the page
const byName = (a, b) => a.name.localeCompare(b.name, "en", { sensitivity: "base" });
