// =========================
// BizFlow CRM — main.js
// =========================

// Калькулятор экономии времени
function calcSavings() {
  const clientsEl = document.getElementById("clientsInput");
  const minutesEl = document.getElementById("minutesInput");
  const out = document.getElementById("hoursSaved");

  if (!clientsEl || !minutesEl || !out) return;

  const clients = Number(clientsEl.value || 0);
  const minutes = Number(minutesEl.value || 0);

  // Условная модель: CRM экономит 35% времени на каждого клиента
  const savedMinutes = clients * minutes * 0.35;
  const hours = Math.round((savedMinutes / 60) * 10) / 10;

  out.textContent = String(hours);
}

// FAQ accordion
function initFaq() {
  const questions = document.querySelectorAll("[data-faq]");
  if (!questions.length) return;

  questions.forEach((btn) => {
    btn.addEventListener("click", () => {
      const answer = btn.nextElementSibling;
      const icon = btn.querySelector(".faq__icon");

      if (!answer) return;

      const isOpen = answer.style.display === "block";
      answer.style.display = isOpen ? "none" : "block";
      if (icon) icon.textContent = isOpen ? "+" : "—";
    });
  });
}

// Простая валидация формы
function initLeadFormValidation() {
  const form = document.getElementById("leadForm");
  if (!form) return;

  form.addEventListener("submit", (event) => {
    const nameField = document.getElementById("nameField");
    const emailField = document.getElementById("emailField");
    const hint = document.getElementById("formHint");

    const name = (nameField?.value || "").trim();
    const email = (emailField?.value || "").trim();

    if (hint) hint.textContent = "";

    if (!name || !email) {
      event.preventDefault();
      if (hint) hint.textContent = "Заполните имя и email, пожалуйста.";
      return;
    }

    // Мини-проверка email
    if (!email.includes("@") || !email.includes(".")) {
      event.preventDefault();
      if (hint) hint.textContent = "Похоже, email введён неверно.";
      return;
    }
  });
}

// Scroll reveal (появление секций/карточек при скролле)
function initScrollReveal() {
  const items = document.querySelectorAll("[data-reveal]");
  if (!items.length) return;

  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  items.forEach((el) => io.observe(el));
}

// Анимация чисел KPI
function animateCounters() {
  const items = document.querySelectorAll("[data-counter]");
  if (!items.length) return;

  items.forEach((el) => {
    const target = Number(el.dataset.counter || 0);
    const duration = 700; // ms
    const start = performance.now();

    function tick(now) {
      const p = Math.min((now - start) / duration, 1);
      const value = Math.round(target * p);
      el.textContent = String(value);

      if (p < 1) requestAnimationFrame(tick);
    }

    // стартуем с 0 (если вдруг в HTML не 0)
    el.textContent = "0";
    requestAnimationFrame(tick);
  });
}

// ScrollSpy (подсветка активного пункта меню)
function initScrollSpy() {
  const links = document.querySelectorAll(".nav__link");
  const ids = ["features", "how", "integrations", "pricing", "faq", "lead"];
  const sections = ids.map((id) => document.getElementById(id)).filter(Boolean);

  if (!links.length || !sections.length) return;

  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          links.forEach((a) => a.classList.remove("is-active"));
          const active = document.querySelector(`.nav__link[href="#${e.target.id}"]`);
          if (active) active.classList.add("is-active");
        }
      });
    },
    { threshold: 0.35 }
  );

  sections.forEach((s) => io.observe(s));
}

// =========================
// Events
// =========================
document.addEventListener("input", (e) => {
  const id = e.target?.id;
  if (id === "clientsInput" || id === "minutesInput") {
    calcSavings();
  }
});

document.addEventListener("DOMContentLoaded", () => {
  calcSavings();
  initFaq();
  initLeadFormValidation();

  initScrollReveal();
  animateCounters();
  initScrollSpy();
});