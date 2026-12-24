// The front page: the slider under the row of robots, and the tabs over the install lines. Runs after site.js, whose make() and dollars() it uses.
{
  const stage = document.querySelector(".stage");
  const floor = stage.querySelector(".floor");
  const room = stage.querySelector(".room");
  const slider = stage.querySelector(".money");
  const sum = stage.querySelector(".ask b");
  const count = stage.querySelector(".within span");
  const list = stage.querySelector(".within a");
  const bots = [...stage.querySelectorAll(".bot")];
  const { first, row, prices } = JSON.parse(stage.querySelector("script").textContent); // both lists with the cheapest first
  const END = Number(slider.max);
  const HALF = 15; // of the handle in home.css: the scale starts and ends at its middle
  const LOW = tidy(row[0] * 0.6);
  const HIGH = Math.max(prices.at(-1), tidy(row.at(-1) * 1.6)); // here every robot fits

  let stops; // [place from 0 to 1, price]: the middle of each robot, and both ends
  let budget = first;
  let run; // the frame of the light that runs once

  function tidy(usd) {
    const unit = 10 ** Math.max(0, Math.floor(Math.log10(usd)) - 1);
    return Math.round(usd / unit) * unit;
  }

  function measure() {
    const width = room.clientWidth - 2 * HALF;
    stops = [[0, LOW], ...bots.map((bot, index) => [(bot.offsetLeft + bot.offsetWidth / 2 - HALF) / width, row[index]]), [1, HIGH]];
  }

  /** Between two robots the price grows by equal ratios. */
  function worth(place) {
    const next = Math.max(1, stops.findIndex(([at]) => at >= place));
    const [[from, low], [to, high]] = [stops[next - 1], stops[next]];
    return tidy(low * (high / low) ** ((place - from) / (to - from)));
  }

  function placeOf(usd) {
    const next = stops.findIndex(([, price], index) => index && price >= usd && price > stops[index - 1][1]);
    if (next < 0) return 1;
    const [[from, low], [to, high]] = [stops[next - 1], stops[next]];
    return from + ((to - from) * Math.log(Math.max(1, usd / low))) / Math.log(high / low);
  }

  function show() {
    const place = slider.value / END;
    budget = worth(place);
    room.style.setProperty("--at", `calc(${HALF}px + ${place} * (100% - ${2 * HALF}px))`);
    slider.style.setProperty("--x", place);
    floor.scrollLeft = place * (floor.scrollWidth - floor.clientWidth);
    bots.forEach((bot, index) => bot.classList.toggle("in", row[index] <= budget));
    const fit = prices.filter((usd) => usd <= budget).length;
    sum.textContent = dollars(budget);
    count.textContent = `${fit || "None"} of the ${prices.length} robots with a public price ${fit > 1 ? "cost" : "costs"} this or less.`;
    list.href = `${root}wiki/robots/index.html?max=${budget}`;
    list.hidden = !fit;
    slider.setAttribute("aria-valuetext", `${dollars(budget)}: ${fit} robot${fit === 1 ? "" : "s"}`);
  }

  const stand = (usd) => {
    slider.value = Math.round(placeOf(usd) * END);
    show();
  };
  const stop = () => (run = cancelAnimationFrame(run));

  /** The amount stays with this entry of the history, for whoever opens a robot and comes back. */
  let wait; // until the slider rests: a browser refuses hundreds of changes in a few seconds
  function save() {
    if (wait) history.replaceState({ ...history.state, budget }, "");
    wait = clearTimeout(wait);
  }
  function keep() {
    clearTimeout(wait);
    wait = setTimeout(save, 250);
  }
  document.addEventListener("click", save, true); // before a link leads away

  function shine() {
    let start;
    const step = (now) => {
      start ??= now; // the clock starts when the page is seen, and not in a tab behind
      const part = Math.min(1, (now - start) / 1500);
      slider.value = Math.round(placeOf(first) * END * (1 - (1 - part) ** 3));
      show();
      run = part < 1 ? requestAnimationFrame(step) : undefined;
    };
    run = requestAnimationFrame(step);
  }

  slider.addEventListener("pointerdown", stop);
  slider.addEventListener("input", () => {
    stop();
    show();
    keep();
  });
  slider.addEventListener("keydown", (event) => {
    const way = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[event.key];
    if (!way || event.altKey || event.ctrlKey || event.metaKey) return;
    event.preventDefault();
    stop();
    let next = Number(slider.value);
    do next += way;
    while (next > 0 && next < END && worth(next / END) === budget);
    slider.value = next; // one press is the next amount, not one of ten thousand steps
    show();
    keep();
  });

  measure();
  const kept = history.state?.budget;
  if (kept || matchMedia("(prefers-reduced-motion: reduce)").matches) stand(kept ?? first);
  else {
    slider.value = 0;
    show();
    shine();
  }
  stage.classList.add("on");
  new ResizeObserver(() => {
    measure();
    if (!run) stand(budget);
  }).observe(room);

  // ---- the install lines: a tab for each agent ----

  const shell = document.querySelector(".shell");
  const parts = [...shell.querySelectorAll("section")];
  const tabs = parts.map((part) => {
    const head = part.querySelector("h3");
    const tab = make("button", { type: "button", role: "tab", id: `tab-${part.id}`, textContent: head.textContent });
    tab.setAttribute("aria-controls", part.id);
    part.role = "tabpanel";
    part.setAttribute("aria-labelledby", tab.id);
    head.remove();
    return tab;
  });
  const choose = (chosen) =>
    tabs.forEach((tab, index) => {
      tab.setAttribute("aria-selected", tab === chosen);
      tab.tabIndex = tab === chosen ? 0 : -1;
      parts[index].hidden = tab !== chosen;
    });
  const strip = make("div", { role: "tablist", ariaLabel: "Your agent" }, ...tabs);
  strip.addEventListener("click", (event) => tabs.includes(event.target) && choose(event.target));
  strip.addEventListener("keydown", (event) => {
    const way = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
    if (!way) return;
    const next = tabs.at((tabs.indexOf(event.target) + way) % tabs.length);
    choose(next);
    next.focus();
  });
  shell.prepend(strip);
  choose(tabs[0]);
}
