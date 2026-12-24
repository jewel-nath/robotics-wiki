// The list of one folder of components or of lab tools, which have a level too. listing.js filters and sorts; versions of one model share a card.
{
  const rows = document.querySelector(".in-table tbody").rows;
  const models = JSON.parse(document.querySelector("#model-data").textContent); // in the order of the table
  models.forEach((model, place) => Object.assign(model, { card: document.getElementById(model.card), row: rows[place] }));

  listing({
    things: models,
    noun: "model",
    group: "kind",
    start: { kind: "", max: null, ...(document.querySelector("[name=level]") && { level: "" }), maker: "", sort: "price", view: "cards" },
    fits: (model, state) =>
      (!state.kind || state.kind.split(",").includes(model.kind)) &&
      (state.max === null || (model.usd !== null && model.usd <= state.max)) &&
      (!state.level || model.level === state.level) &&
      (!state.maker || model.maker === state.maker),
    orders: { price: byPrice, name: byName, used: (a, b) => b.robots - a.robots },
  });
}
