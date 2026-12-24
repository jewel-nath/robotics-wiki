// The list of a section of text pages: a field that filters it by words, and a table as its second view. The builder writes all entries and
// rows into the page, and gives the field only to a long list. The address holds both: ?find=lidar&view=table
{
  const list = document.querySelector(".names");
  const field = list.querySelector("[name=find]");
  const status = list.querySelector("[role=status]");
  const none = list.querySelector(".none");
  const groups = [...list.querySelectorAll(".groups section")];
  const bodies = [...list.querySelectorAll(".in-table tbody")];
  const views = [...list.querySelectorAll("button[data-view]")];
  const rows = new Map(bodies.flatMap((body) => [...body.rows]).map((row) => [row.querySelector("td a")?.href, row]));
  const entries = [...list.querySelectorAll(".groups li")].map((item) => {
    const row = rows.get(item.querySelector("a").href);
    return { item, row, text: `${item.textContent} ${item.dataset.words} ${row?.textContent}`.toLowerCase() };
  });
  let view = "list";

  function draw() {
    const words = field?.value.toLowerCase().split(/\s+/).filter(Boolean) ?? [];
    let shown = 0;
    for (const { item, row, text } of entries) {
      const fits = words.every((word) => text.includes(word));
      item.hidden = row.hidden = !fits;
      shown += fits;
    }
    for (const group of groups) group.hidden = !group.querySelector("li:not([hidden])");
    for (const body of bodies) body.hidden = !body.querySelector("tr:not(.group, [hidden])");
    list.dataset.view = view;
    for (const button of views) button.setAttribute("aria-pressed", button.dataset.view === view);
    const count = shown === entries.length ? status.dataset.all : shown ? `${shown} of ${status.dataset.all}` : "Nothing fits";
    if (status.textContent !== count) status.textContent = count;
    none.hidden = shown > 0;
  }

  function read() {
    const query = new URLSearchParams(location.search);
    if (field) field.value = query.get("find") ?? "";
    view = query.get("view") === "table" ? "table" : "list";
    draw();
  }

  function address() {
    const query = new URLSearchParams();
    if (field?.value.trim()) query.set("find", field.value.trim());
    if (view === "table") query.set("view", view);
    return location.pathname + (query.size ? `?${query}` : "");
  }

  let wait; // until the typing rests: a browser refuses hundreds of new addresses in a few seconds
  field?.addEventListener("input", () => {
    draw();
    clearTimeout(wait);
    wait = setTimeout(() => history.replaceState(null, "", address()), 250);
  });
  list.querySelector(".filters").addEventListener("submit", (event) => event.preventDefault());
  for (const button of views) {
    button.addEventListener("click", () => {
      if (view === button.dataset.view) return;
      clearTimeout(wait);
      view = button.dataset.view;
      draw();
      history.pushState(null, "", address());
    });
  }
  none.querySelector("button")?.addEventListener("click", () => {
    field.value = "";
    draw();
    history.replaceState(null, "", address());
    field.focus();
  });
  addEventListener("popstate", () => {
    clearTimeout(wait);
    read();
  });
  read();
}
