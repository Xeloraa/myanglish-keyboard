/* Local overlay tool. No engine. No analytics. Does not write raw files. */
(function () {
  "use strict";
  const PHENOMENA = [
    "vowel_variation", "consonant_variation", "doubled_letters", "omitted_letters",
    "inserted_letters", "phonetic_spelling", "syllable_boundary_variation",
    "spacing_variation", "merged_words", "separated_words", "abbreviation",
    "english_code_switch", "burmese_english_code_switch", "typo", "repeated_character",
    "punctuation_variation", "colloquial_spelling", "ambiguous_pronunciation", "unknown_other"
  ];
  const overlays = [];
  let rows = [];
  let primaryById = {};
  let secondaryById = {};
  let i = 0;

  function parseJsonl(text) {
    return text.split(/\n/).filter(Boolean).map(function (line) { return JSON.parse(line); });
  }
  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function mode() { return document.getElementById("mode").value; }

  function showMode() {
    document.getElementById("pri-wrap").classList.toggle("hidden", mode() !== "adjudicate");
    document.getElementById("sec-wrap").classList.toggle("hidden", mode() !== "adjudicate");
    show();
  }

  function phenomenaBoxes() {
    return PHENOMENA.map(function (item) {
      return "<label class='consent-item'><input type='checkbox' class='phen' value='" + item + "'> " + item + "</label>";
    }).join("");
  }

  function show() {
    const box = document.getElementById("item");
    const row = rows[i];
    if (!row) {
      box.innerHTML = "<p>No more rows, or no raw file loaded.</p>";
      return;
    }
    const rawText = row.raw_myanglish || row.myanglish || "";
    let extra = "";
    if (mode() === "adjudicate") {
      const a = primaryById[row.id] || {};
      const b = secondaryById[row.id] || {};
      const aRefs = JSON.stringify(a.references || a.target_references || [], null, 2);
      const bRefs = JSON.stringify(b.references || b.target_references || [], null, 2);
      extra =
        "<p><strong>Annotator A</strong></p><pre>" + esc(aRefs) + "</pre>" +
        "<p>A labels: " + esc((a.phenomena || []).join(", ")) + " · " + esc(a.ambiguity_class || "") + "</p>" +
        "<p>A notes: " + esc(a.notes_private || a.notes || "") + "</p>" +
        "<p><strong>Annotator B</strong></p><pre>" + esc(bRefs) + "</pre>" +
        "<p>B labels: " + esc((b.phenomena || []).join(", ")) + " · " + esc(b.ambiguity_class || "") + "</p>" +
        "<p>B notes: " + esc(b.notes_private || b.notes || "") + "</p>" +
        "<p><strong>Difference</strong></p><pre>" + esc(aRefs === bRefs ? "references match" : "references differ") + "</pre>" +
        "<p class='muted'>Difference is for the adjudicator. Raw text above is read-only.</p>" +
        "<label>Adjudication action <select id='adj'>" +
        "<option value='select_a'>select A</option><option value='select_b'>select B</option>" +
        "<option value='new_reference'>enter a new / combined reference</option>" +
        "<option value='unresolved'>mark unresolved</option><option value='reject'>reject</option>" +
        "</select></label>";
    }
    const blindNote = mode() === "secondary"
      ? "<p class='muted'>Blind second pass: primary answers are not shown.</p>"
      : "";
    box.innerHTML =
      "<p>Record " + (i + 1) + " / " + rows.length + " · " + esc(row.id) + "</p>" +
      blindNote +
      "<p><strong>Original Myanglish (read-only)</strong></p><pre>" + esc(rawText) + "</pre>" +
      "<p><strong>Context / task</strong></p><pre>" + esc((row.context || row.scenario || "") + " " + (row.task_id || "") + " " + (row.category || "")) + "</pre>" +
      extra +
      "<label>Decision <select id='st'><option>confirmed</option><option>probable</option><option>ambiguous</option><option>unresolved</option><option>rejected</option></select></label>" +
      "<label>Ambiguity class <select id='amb'><option value='clear'>CLEAR</option><option value='multi_reference'>MULTI_REFERENCE</option><option value='ambiguous'>AMBIGUOUS</option><option value='unresolved'>UNRESOLVED</option></select></label>" +
      "<label>Target Burmese references (one per line)<textarea id='refs' spellcheck='false'></textarea></label>" +
      "<label>Normalized Burmese (optional, one per line)<textarea id='norm' spellcheck='false'></textarea></label>" +
      "<label class='consent-item'><input type='checkbox' id='oov'> OOV</label>" +
      "<label class='consent-item'><input type='checkbox' id='code'> Code-switching</label>" +
      "<p>Spelling phenomena</p>" + phenomenaBoxes() +
      "<label>Note for unknown/other<input id='other' autocomplete='off'></label>" +
      "<label>Confidence <select id='conf'><option>high</option><option>medium</option><option>low</option><option>uncertain</option></select></label>" +
      "<label>Private researcher notes<input id='priv' autocomplete='off'></label>" +
      "<button type='button' id='keep'>Save overlay row</button>" +
      "<p class='muted'>Submitting cannot edit the raw file.</p>";
    document.getElementById("keep").onclick = saveRow;
  }

  function saveRow() {
    const row = rows[i];
    let refs = document.getElementById("refs").value.split(/\n/).map(function (s) { return s.trim(); }).filter(Boolean);
    const norm = document.getElementById("norm").value.split(/\n/).map(function (s) { return s.trim(); }).filter(Boolean);
    const phen = Array.prototype.map.call(document.querySelectorAll(".phen:checked"), function (el) { return el.value; });
    const adj = document.getElementById("adj");
    const action = adj ? adj.value : "";
    let selectedFrom = "";
    let pipeline = mode() === "adjudicate" ? "adjudicated" : (mode() === "secondary" ? "second_annotated" : "primary_annotated");
    let status = document.getElementById("st").value;
    if (mode() === "adjudicate") {
      const a = primaryById[row.id] || {};
      const b = secondaryById[row.id] || {};
      function linesFrom(rec) {
        const items = rec.target_references || (rec.references || []).map(function (item) {
          return item && item.burmese ? item.burmese : String(item || "");
        });
        return items.filter(Boolean);
      }
      if (action === "select_a") {
        selectedFrom = "a";
        if (!refs.length) refs = linesFrom(a);
      } else if (action === "select_b") {
        selectedFrom = "b";
        if (!refs.length) refs = linesFrom(b);
      } else if (action === "new_reference") {
        selectedFrom = "new";
      } else if (action === "unresolved") {
        pipeline = "unresolved";
        status = "unresolved";
      } else if (action === "reject") {
        pipeline = "rejected";
        status = "rejected";
      }
    }
    overlays.push({
      annotation_schema_version: "1.0.0",
      id: "r_" + Math.random().toString(36).slice(2, 14),
      raw_record_id: row.id,
      annotator_id: document.getElementById("ann").value,
      annotation_status: status,
      references: refs.map(function (b, idx) { return { burmese: b, is_primary: idx === 0 }; }),
      target_references: refs,
      normalized_references: norm,
      is_ambiguous: document.getElementById("amb").value !== "clear",
      ambiguity_class: document.getElementById("amb").value,
      is_code_switched: document.getElementById("code").checked,
      is_oov: document.getElementById("oov").checked,
      phenomena: phen,
      phenomena_other: document.getElementById("other").value,
      confidence: document.getElementById("conf").value,
      notes_private: document.getElementById("priv").value,
      round: mode() === "secondary" ? "secondary" : (mode() === "adjudicate" ? "adjudication" : "primary"),
      pipeline_status: pipeline,
      adjudication_action: action,
      adjudicator_id: mode() === "adjudicate" ? document.getElementById("ann").value : "",
      selected_from: selectedFrom,
      created_at: new Date().toISOString()
    });
    i += 1;
    show();
  }

  document.getElementById("mode").onchange = showMode;
  document.getElementById("raw").onchange = function (ev) {
    const file = ev.target.files[0];
    if (!file) return;
    file.text().then(function (text) { rows = parseJsonl(text); i = 0; overlays.length = 0; show(); });
  };
  document.getElementById("primary").onchange = function (ev) {
    const file = ev.target.files[0];
    if (!file) return;
    file.text().then(function (text) {
      primaryById = {};
      parseJsonl(text).forEach(function (row) { primaryById[row.raw_record_id || row.id] = row; });
      show();
    });
  };
  document.getElementById("secondary").onchange = function (ev) {
    const file = ev.target.files[0];
    if (!file) return;
    file.text().then(function (text) {
      secondaryById = {};
      parseJsonl(text).forEach(function (row) { secondaryById[row.raw_record_id || row.id] = row; });
      show();
    });
  };
  document.getElementById("save").onclick = function () {
    const blob = new Blob([overlays.map(function (row) { return JSON.stringify(row); }).join("\n") + (overlays.length ? "\n" : "")], { type: "application/jsonl" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "annotations_overlay.jsonl";
    a.click();
  };
  showMode();
})();
