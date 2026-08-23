/* Collection UI. No analytics. No engine. No autocomplete suggestions. */
(function () {
  "use strict";

  const state = {
    lang: "en",
    config: null,
    sessionId: "",
    participantId: "",
    tasks: [],
    index: 0,
    step: "intro",
  };

  const t = {
    en: {
      introTitle: "Myanglish typing study",
      intro: "This study asks how people naturally type Burmese with Latin letters (Myanglish). You will type short chat-like answers. You do not need to install a keyboard app. You can stop at any time.",
      duration: "Approximate time",
      who: "Study contact (placeholder until a researcher fills it in)",
      start: "Continue",
      ageTitle: "Age check",
      ageHelp: "The researcher sets a minimum age before launch. Default is 18.",
      ageBox: "I confirm I meet the minimum age shown above.",
      infoTitle: "What this study does",
      infoBody: "You will see Burmese phrases or short chat situations and type how you would write them in Myanglish. We store only the answers you submit, a random participant code, consent choices, and optional background questions. We do not collect your name, email, phone, address, location, IP address, keyboard history, or other apps. This page does not correct your spelling and does not show a “right” Myanglish form.",
      use: "Why: to study natural spelling variation and later test computer systems that convert Myanglish into Burmese.",
      publish: "Anonymized examples may be used in research papers or a public dataset only if you separately allow that below.",
      stop: "Participation is voluntary. You may stop now or later. To withdraw later, contact the researcher with your participant code.",
      consentTitle: "Consent",
      c1: "I agree to take part in this study.",
      c2: "I allow my anonymized answers to be used for this research.",
      c3: "I allow anonymized examples to appear in a public dataset.",
      c4: "I also allow anonymized examples to be quoted in a research paper.",
      cNote: "These are separate choices. You can take part without allowing public release.",
      metaTitle: "Optional background",
      metaHelp: "Skip any item. These help interpret spelling habits. They are not required.",
      pidTitle: "Your participant code",
      pidHelp: "Use a researcher-given code or generate one. It must look like p_ plus random letters and numbers. Do not use your name.",
      generate: "Generate a code",
      begin: "Start tasks",
      taskOf: "Task",
      intended: "Intended Burmese meaning (one line per acceptable wording)",
      confidence: "How sure are you that this is how you would usually type it?",
      different: "I would sometimes type this differently",
      alt: "If yes, another way you might type it (optional)",
      submit: "Submit this answer",
      skipStop: "Stop and leave",
      doneTitle: "Thank you",
      doneBody: "You can close this page. Keep your participant code if you may want to withdraw later.",
      error: "Something could not be saved. Check the fields and try again.",
    },
    my: {
      introTitle: "Myanglish ရေးသားမှု လေ့လာချက်",
      intro: "ဤလေ့လာချက်သည် လူများ မြန်မာစာကို လက်တင်အက္ခရာ (Myanglish) ဖြင့် သဘာဝအတိုင်း မည်သို့ရေးသည်ကို မေးသည်။ ချတ်စာတိုများ ရေးရမည်။ ကီးဘုတ်အက်ပ် ထည့်သွင်းရန် မလိုပါ။ အချိန်မရွေး ရပ်နိုင်သည်။",
      duration: "ခန့်မှန်းကြာချိန်",
      who: "ဆက်သွယ်ရန် (သုတေသီက နောက်မှ ဖြည့်ရမည့် နေရာလွတ်)",
      start: "ဆက်ရန်",
      ageTitle: "အသက်စစ်ဆေးမှု",
      ageHelp: "မစုဆောင်းမီ သုတေသီက အနည်းဆုံးအသက် သတ်မှတ်ရမည်။ ပုံသေမှာ ၁၈ ဖြစ်သည်။",
      ageBox: "အထက်တွင် ပြထားသည့် အနည်းဆုံးအသက် ပြည့်ကြောင်း အတည်ပြုသည်။",
      infoTitle: "ဤလေ့လာချက် လုပ်မည့်အရာ",
      infoBody: "မြန်မာစာတို သို့မဟုတ် ချတ်အခြေအနေကို ပြပြီး Myanglish ဖြင့် သင်ရေးဖြစ်သည့်အတိုင်း ရေးရမည်။ တင်သွင်းသည့် အဖြေ၊ ကျပန်းကုဒ်၊ သဘောတူညီချက်နှင့် ဆန္ဒရှိမှ ဖြေသော နောက်ခံမေးခွန်းသာ သိမ်းသည်။ အမည်၊ အီးမေးလ်၊ ဖုန်း၊ လိပ်စာ၊ တည်နေရာ၊ IP၊ ကီးဘုတ်မှတ်တမ်း မစုပါ။ စာလုံးပေါင်း ပြင်မည်မဟုတ်၊ မှန်ကန်သော Myanglish ပုံစံကိုလည်း မပြပါ။",
      use: "ရည်ရွယ်ချက်: သဘာဝစာလုံးပေါင်း ကွဲလွဲမှုကို လေ့လာရန်နှင့် နောက်ပိုင်း ကွန်ပျူတာစနစ် စမ်းသပ်ရန်။",
      publish: "အမည်မဖော်သော ဥပမာများကို စာတမ်း သို့မဟုတ် အများပြည်သူဒေတာတွင် ထည့်ရန် သီးခြားခွင့်ပြုမှသာ ဖြစ်သည်။",
      stop: "ပါဝင်မှုသည် ဆန္ဒအလျောက်ဖြစ်သည်။ ယခုရပ်နိုင်သည်။ နောက်မှ ပြန်ရုပ်သိမ်းလိုလျှင် ပါဝင်သူကုဒ်ဖြင့် ဆက်သွယ်ပါ။",
      consentTitle: "သဘောတူညီချက်",
      c1: "ဤလေ့လာချက်တွင် ပါဝင်ရန် သဘောတူသည်။",
      c2: "အမည်မဖော်သော အဖြေများကို ဤသုတေသနအတွက် သုံးရန် ခွင့်ပြုသည်။",
      c3: "အမည်မဖော်သော ဥပမာများကို အများပြည်သူဒေတာတွင် ဖော်ပြရန် ခွင့်ပြုသည်။",
      c4: "အမည်မဖော်သော ဥပမာများကို သုတေသနစာတမ်းတွင် ကိုးကားရန်လည်း ခွင့်ပြုသည်။",
      cNote: "ဤအချက်များကို တစ်ခုတည်းအဖြစ် မပေါင်းပါ။ အများပြည်သူထုတ်ရန် မခွင့်ပြုဘဲ ပါဝင်နိုင်သည်။",
      metaTitle: "ဆန္ဒရှိမှ ဖြေရန် နောက်ခံ",
      metaHelp: "မဖြေလိုသော အချက်ကို ကျော်ပါ။ စာရေးသားမှုဓလေ့ကို နားလည်ရန်သာ။ မဖြစ်မနေ မဟုတ်ပါ။",
      pidTitle: "ပါဝင်သူကုဒ်",
      pidHelp: "သုတေသီပေးသော ကုဒ် သို့မဟုတ် အသစ်ထုတ်ပါ။ p_ နှင့် ကျပန်းအက္ခရာ ဖြစ်ရမည်။ အမည် မသုံးပါနှင့်။",
      generate: "ကုဒ်ထုတ်ရန်",
      begin: "အလုပ်စရန်",
      taskOf: "အလုပ်",
      intended: "ရည်ရွယ်ထားသော မြန်မာလိုအဓိပ္ပာယ် (တစ်ကြောင်းလျှင် တစ်မျိုး)",
      confidence: "ဤပုံစံအတိုင်း ပုံမှန်ရေးသည်ဟု မည်မျှသေချာသနည်း။",
      different: "တစ်ခါတစ်ရံ အခြားပုံစံနှင့် ရေးတတ်သည်",
      alt: "ဟုတ်ပါက အခြားရေးတတ်သည့်ပုံစံ (မဖြည့်လည်းရသည်)",
      submit: "ဤအဖြေကို တင်ရန်",
      skipStop: "ရပ်ပြီး ထွက်ရန်",
      doneTitle: "ကျေးဇူးတင်ပါသည်",
      doneBody: "ဤစာမျက်နှာကို ပိတ်နိုင်သည်။ နောက်မှ ရုပ်သိမ်းလိုလျှင် ပါဝင်သူကုဒ်ကို သိမ်းထားပါ။",
      error: "မသိမ်းနိုင်ပါ။ ပြန်စစ်ပါ။",
    },
  };

  function text(key) {
    return t[state.lang][key];
  }

  function el(html) {
    const wrap = document.createElement("div");
    wrap.innerHTML = html.trim();
    return wrap.firstElementChild;
  }

  async function api(path, body) {
    const res = await fetch(path, {
      method: body ? "POST" : "GET",
      headers: { "Content-Type": "application/json" },
      body: body ? JSON.stringify(body) : undefined,
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "error");
    return data;
  }

  function render() {
    const root = document.getElementById("app");
    root.innerHTML = "";
    if (state.step === "intro") root.appendChild(viewIntro());
    else if (state.step === "age") root.appendChild(viewAge());
    else if (state.step === "info") root.appendChild(viewInfo());
    else if (state.step === "consent") root.appendChild(viewConsent());
    else if (state.step === "meta") root.appendChild(viewMeta());
    else if (state.step === "pid") root.appendChild(viewPid());
    else if (state.step === "task") root.appendChild(viewTask());
    else root.appendChild(viewDone());
  }

  function viewIntro() {
    const c = state.config || {};
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h1>" + text("introTitle") + "</h1>" +
      "<p>" + text("intro") + "</p>" +
      "<p><strong>" + text("duration") + ":</strong> " + (c.approximate_duration || "") + "</p>" +
      "<p><strong>" + text("who") + ":</strong><br>" +
      (c.researcher_name || "") + "<br>" + (c.researcher_email || "") + "<br>" +
      (c.institution || "") + "</p>" +
      "<button type='button' id='go'>" + text("start") + "</button>";
    box.querySelector("#go").onclick = function () { state.step = "age"; render(); };
    return box;
  }

  function viewAge() {
    const min = (state.config && state.config.minimum_participant_age) || 18;
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("ageTitle") + "</h2>" +
      "<p>" + text("ageHelp") + "</p>" +
      "<p><strong>" + min + "</strong></p>" +
      "<label class='consent-item'><input type='checkbox' id='age'> " + text("ageBox") + "</label>" +
      "<button type='button' id='go'>" + text("start") + "</button>";
    box.querySelector("#go").onclick = function () {
      if (!box.querySelector("#age").checked) return;
      state.ageAttested = true;
      state.step = "info";
      render();
    };
    return box;
  }

  function viewInfo() {
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("infoTitle") + "</h2>" +
      "<p>" + text("infoBody") + "</p>" +
      "<p>" + text("use") + "</p>" +
      "<p>" + text("publish") + "</p>" +
      "<p>" + text("stop") + "</p>" +
      "<button type='button' id='go'>" + text("start") + "</button>";
    box.querySelector("#go").onclick = function () { state.step = "consent"; render(); };
    return box;
  }

  function viewConsent() {
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("consentTitle") + "</h2>" +
      "<p class='muted'>" + text("cNote") + "</p>" +
      "<label class='consent-item'><input type='checkbox' id='c1'> " + text("c1") + "</label>" +
      "<label class='consent-item'><input type='checkbox' id='c2'> " + text("c2") + "</label>" +
      "<label class='consent-item'><input type='checkbox' id='c3'> " + text("c3") + "</label>" +
      "<label class='consent-item'><input type='checkbox' id='c4'> " + text("c4") + "</label>" +
      "<p class='error hidden' id='err'></p>" +
      "<button type='button' id='go'>" + text("start") + "</button>";
    box.querySelector("#go").onclick = function () {
      state.consent = {
        participation: box.querySelector("#c1").checked,
        research_use: box.querySelector("#c2").checked,
        public_release: box.querySelector("#c3").checked,
        publication_examples: box.querySelector("#c4").checked,
        age_attested: !!state.ageAttested,
      };
      if (!state.consent.participation || !state.consent.research_use) {
        box.querySelector("#err").textContent = text("error");
        box.querySelector("#err").classList.remove("hidden");
        return;
      }
      state.step = "meta";
      render();
    };
    return box;
  }

  function viewMeta() {
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("metaTitle") + "</h2>" +
      "<p class='muted'>" + text("metaHelp") + "</p>" +
      fieldSelect("age_range", "Age range / အသက်အပိုင်း", ["", "18-24", "25-34", "35-44", "45-54", "55-64", "65+", "prefer_not_to_say"]) +
      fieldSelect("region_broad", "Broad region / ဒေသအကျယ်", ["", "myanmar", "thailand", "singapore", "malaysia", "other_sea", "other_diaspora", "prefer_not_to_say"]) +
      "<label>Primary language / အဓိကဘာသာ<input id='primary_language' maxlength='32' autocomplete='off'></label>" +
      fieldSelect("burmese_proficiency", "Burmese / မြန်မာစာ", ["", "native", "fluent", "heritage", "learner", "prefer_not_to_say"]) +
      fieldSelect("myanglish_frequency", "Myanglish use / Myanglish သုံးမှု", ["", "daily", "weekly", "monthly", "rarely", "never", "prefer_not_to_say"]) +
      fieldSelect("typing_platform", "Usual device / သုံးများသည့်ကိရိယာ", ["", "phone", "computer", "both", "prefer_not_to_say"]) +
      "<button type='button' id='go'>" + text("start") + "</button>";
    box.querySelector("#go").onclick = function () {
      state.metadata = {
        age_range: box.querySelector("#age_range").value,
        region_broad: box.querySelector("#region_broad").value,
        primary_language: box.querySelector("#primary_language").value,
        burmese_proficiency: box.querySelector("#burmese_proficiency").value,
        uses_myanglish_regularly: null,
        myanglish_frequency: box.querySelector("#myanglish_frequency").value,
        typing_platform: box.querySelector("#typing_platform").value,
      };
      state.step = "pid";
      render();
    };
    return box;
  }

  function fieldSelect(id, label, options) {
    return "<label>" + label + "<select id='" + id + "'>" +
      options.map(function (opt) { return "<option value='" + opt + "'>" + (opt || "—") + "</option>"; }).join("") +
      "</select></label>";
  }

  function viewPid() {
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("pidTitle") + "</h2>" +
      "<p>" + text("pidHelp") + "</p>" +
      "<label><input id='pid' autocomplete='off' spellcheck='false' maxlength='24'></label>" +
      "<button type='button' class='secondary' id='gen'>" + text("generate") + "</button>" +
      "<button type='button' id='go'>" + text("begin") + "</button>" +
      "<p class='error hidden' id='err'></p>";
    box.querySelector("#gen").onclick = async function () {
      try {
        const data = await api("/api/session", {});
        state.sessionId = data.session_id;
        state.participantId = data.participant_id;
        box.querySelector("#pid").value = data.participant_id;
      } catch (err) {
        box.querySelector("#err").textContent = text("error");
        box.querySelector("#err").classList.remove("hidden");
      }
    };
    box.querySelector("#go").onclick = async function () {
      try {
        const pid = box.querySelector("#pid").value.trim();
        const data = state.sessionId && state.participantId === pid
          ? { session_id: state.sessionId, participant_id: pid }
          : await api("/api/session", { participant_id: pid || undefined });
        state.sessionId = data.session_id;
        state.participantId = data.participant_id;
        const consented = await api("/api/consent", Object.assign({
          session_id: state.sessionId,
          metadata: state.metadata || {},
        }, state.consent));
        state.tasks = consented.tasks;
        state.index = 0;
        state.step = "task";
        render();
      } catch (err) {
        box.querySelector("#err").textContent = err.message || text("error");
        box.querySelector("#err").classList.remove("hidden");
      }
    };
    return box;
  }

  function viewTask() {
    const task = state.tasks[state.index];
    if (!task) {
      state.step = "done";
      return viewDone();
    }
    const box = el("<section class='card'></section>");
    const prompt = task.task_type === "prompted_natural_typing"
      ? "<div class='target' lang='my'>" + escapeHtml(task.target_burmese[0] || "") + "</div>"
      : "<p>" + escapeHtml(state.lang === "my" ? task.scenario_my : task.scenario_en) + "</p>";
    const intended = task.task_type === "free_natural_input"
      ? "<label>" + text("intended") + "<textarea id='intended' autocomplete='off' spellcheck='false'></textarea></label>"
      : "";
    box.innerHTML =
      "<p class='progress'>" + text("taskOf") + " " + (state.index + 1) + " / " + state.tasks.length + "</p>" +
      "<p>" + escapeHtml(state.lang === "my" ? task.instruction_my : task.instruction_en) + "</p>" +
      prompt +
      "<label>Myanglish<textarea id='raw' autocomplete='off' autocorrect='off' autocapitalize='off' spellcheck='false'></textarea></label>" +
      intended +
      "<label>" + text("confidence") +
      "<select id='conf'><option value=''>—</option><option value='high'>high</option><option value='medium'>medium</option><option value='low'>low</option></select></label>" +
      "<label class='consent-item'><input type='checkbox' id='diff'> " + text("different") + "</label>" +
      "<label>" + text("alt") + "<input id='alt' autocomplete='off' spellcheck='false'></label>" +
      "<button type='button' id='go'>" + text("submit") + "</button>" +
      "<button type='button' class='danger' id='stop'>" + text("skipStop") + "</button>" +
      "<p class='error hidden' id='err'></p>";
    box.querySelector("#stop").onclick = function () { state.step = "done"; render(); };
    box.querySelector("#go").onclick = async function () {
      try {
        await api("/api/submit", {
          session_id: state.sessionId,
          task_id: task.task_id,
          raw_myanglish: box.querySelector("#raw").value,
          intended_burmese: box.querySelector("#intended") ? box.querySelector("#intended").value : [],
          self_confidence: box.querySelector("#conf").value,
          would_type_differently: box.querySelector("#diff").checked,
          alternate_self_report: box.querySelector("#alt").value,
        });
        state.index += 1;
        if (state.index >= state.tasks.length) state.step = "done";
        render();
      } catch (err) {
        box.querySelector("#err").textContent = err.message || text("error");
        box.querySelector("#err").classList.remove("hidden");
      }
    };
    return box;
  }

  function viewDone() {
    const box = el("<section class='card'></section>");
    box.innerHTML =
      "<h2>" + text("doneTitle") + "</h2>" +
      "<p>" + text("doneBody") + "</p>" +
      "<p><strong>" + (state.participantId || "") + "</strong></p>";
    return box;
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  document.getElementById("lang-en").onclick = function () {
    state.lang = "en";
    document.documentElement.lang = "en";
    render();
  };
  document.getElementById("lang-my").onclick = function () {
    state.lang = "my";
    document.documentElement.lang = "my";
    render();
  };

  api("/api/config").then(function (cfg) {
    state.config = cfg;
    document.getElementById("mode-note").textContent = "Mode: " + cfg.mode + ". Engine suggestions are off.";
    render();
  }).catch(function () {
    document.getElementById("app").textContent = "Could not load /api/config. Start the collection server.";
  });
})();
