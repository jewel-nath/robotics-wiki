// The page Hardware: finds a part by its words or its maker, among all models. Runs after site.js, whose make(), dollars() and root it uses.
{
  const form = document.querySelector(".find-part");
  const field = form.elements.q;
  const results = document.querySelector(".results-of");
  const heading = results.querySelector("h2");
  const list = results.querySelector("ul");
  const everything = document.querySelector(".everything");

  let files;
  const load = () =>
    (files ??= fetch(root + form.dataset.file)
      .then((answer) => (answer.ok ? answer.json() : Promise.reject(answer.status)))
      .then(({ makers, models }) => {
        for (const model of models) model.text = `${makers[model.maker] ?? ""} ${model.name} ${model.kind} ${model.words}`.toLowerCase();
        return { makers, models };
      })
      .catch(() => (files = undefined))); // the next try may work

  const card = (model, makers) => {
    const shot = make("span", { className: "shot" }, model.picture ? make("img", { className: "on-white", src: root + model.picture, alt: "", loading: "lazy", width: 240, height: 240 }) : make("em", { textContent: "No picture yet" }));
    const price = make("i", { textContent: model.usd === null ? "No price yet" : dollars(model.usd) });
    if (model.day) price.append(" ", make("small", { textContent: `on ${model.day}` }));
    const by = make("span", { textContent: `${makers[model.maker] ?? "No single maker"}, ${model.kind}` });
    return make("li", {}, make("a", { href: root + model.page }, shot, make("b", { textContent: model.name }), by, price));
  };

  /** Shows what the address asks for: ?maker= or ?q=. */
  async function show() {
    const address = location.search;
    const asked = new URLSearchParams(address);
    const maker = asked.get("maker");
    const words = (asked.get("q") ?? "").trim();
    if (field.value.trim() !== words) field.value = words;
    results.hidden = everything.hidden = false;
    if (!maker && !words) return void (results.hidden = true);
    const found = await load();
    if (location.search !== address) return; // asked anew meanwhile
    everything.hidden = true;
    if (!found) return void ((heading.textContent = "The list did not load. Try again."), list.replaceChildren());
    const parts = words.toLowerCase().split(/\s+/);
    const fit = found.models.filter((model) => (maker ? model.maker === maker : parts.every((part) => model.text.includes(part))));
    const name = maker ? (found.makers[maker] ?? maker) : `“${words}”`;
    heading.textContent = fit.length ? `${name}: ${fit.length} ${fit.length === 1 ? "model" : "models"}` : `Nothing fits ${name}`;
    list.replaceChildren(...fit.map((model) => card(model, found.makers)));
  }

  field.addEventListener("focus", load);
  field.addEventListener("input", () => {
    const words = field.value.trim();
    history.replaceState(null, "", words ? `?q=${encodeURIComponent(words)}` : location.pathname);
    show();
  });
  form.addEventListener("submit", (event) => event.preventDefault());
  // A link inside this page, such as a company or "Show all hardware": the way back leads to what was shown before.
  document.querySelector("main").addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || link.pathname !== location.pathname) return;
    if (link.hash) return void (location.search && (history.replaceState(null, "", location.pathname), show())); // to a heading that is hidden now
    event.preventDefault();
    history.pushState(null, "", link.href);
    show();
    scrollTo(0, 0);
  });
  addEventListener("popstate", show);
  show();
}
