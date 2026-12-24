// The AI toolbox. listing.js filters and sorts; a tool with several jobs is shown at each of them.
{
  const rows = document.querySelector(".in-table tbody").rows;
  const tools = JSON.parse(document.querySelector("#tool-data").textContent); // in the order of the table, those with the strongest proof first
  tools.forEach((tool, place) => Object.assign(tool, { card: document.getElementById(tool.id), row: rows[place] }));

  listing({
    things: tools,
    noun: "tool",
    group: "job",
    start: { job: "", kind: "", price: "", proof: "", sort: "proof", view: "cards" },
    fits: (tool, state) =>
      (!state.job || state.job.split(",").some((job) => tool.jobs.includes(job))) && ["kind", "price", "proof"].every((name) => !state[name] || tool[name] === state[name]),
    orders: { proof: () => 0, name: byName },
  });
}
