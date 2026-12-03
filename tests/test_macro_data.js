const test = require("node:test");
const assert = require("node:assert/strict");
const { parseEurostat, parseEcbCsv, definitions } = require("../site/assets/macro-data.js");

test("Eurostat JSON-stat parser handles time as the last dimension", () => {
  const payload = {
    id: ["geo", "time"], size: [1, 3],
    dimension: { time: { category: { index: { "2024-01": 0, "2024-02": 1, "2024-03": 2 } } } },
    value: [2.1, 2.2, 2.0]
  };
  assert.deepEqual(parseEurostat(payload), [
    { period: "2024-01", value: 2.1 },
    { period: "2024-02", value: 2.2 },
    { period: "2024-03", value: 2.0 }
  ]);
});

test("Eurostat JSON-stat parser handles time as the first dimension and sparse values", () => {
  const payload = {
    id: ["time", "geo"], size: [3, 1],
    dimension: { time: { category: { index: { "2024-Q1": 0, "2024-Q2": 1, "2024-Q3": 2 } } } },
    value: { "0": 1.4, "2": 1.8 }
  };
  assert.deepEqual(parseEurostat(payload), [
    { period: "2024-Q1", value: 1.4 },
    { period: "2024-Q3", value: 1.8 }
  ]);
});

test("ECB CSV parser extracts dates and observations", () => {
  const csv = "KEY,TIME_PERIOD,OBS_VALUE\nFM.D.U2,2024-01-01,4.00\nFM.D.U2,2024-01-02,4.00\n";
  assert.deepEqual(parseEcbCsv(csv), [
    { period: "2024-01-01", value: 4 },
    { period: "2024-01-02", value: 4 }
  ]);
});

test("configured official series have provenance and fixed filters", () => {
  assert.equal(definitions.length, 4);
  for (const item of definitions) {
    assert.ok(item.sourceUrl.startsWith("https://"));
    assert.ok(item.source);
    assert.ok(item.title);
  }
  assert.equal(definitions.find(x => x.id === "eurostat-gdp").params.unit, "CLV_PCH_SM");
  assert.equal(definitions.find(x => x.id === "eurostat-unemployment").params.s_adj, "SA");
  const hicp = definitions.find(x => x.id === "eurostat-hicp");
  assert.equal(hicp.dataset, "prc_hicp_minr");
  assert.deepEqual(hicp.params, { freq: "M", geo: "EA21", unit: "RCH_A", coicop18: "CP00", sinceTimePeriod: "2020-01" });
});
