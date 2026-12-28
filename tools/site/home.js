// The front page: the search of the bar waits while the large field is in sight, and the tabs over the install lines. Runs after site.js, whose make() it uses.
{
  new IntersectionObserver(([field]) => document.body.classList.toggle("at-top", field.isIntersecting), { rootMargin: "-66px 0px 0px" }).observe(document.querySelector(".field"));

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
