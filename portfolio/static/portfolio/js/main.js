(() => {
  const root = document.documentElement;
  const themeToggle = document.getElementById("themeToggle");
  const themeIcon = document.getElementById("themeIcon");

  const applyTheme = (theme) => {
    root.setAttribute("data-theme", theme);
    if (themeIcon) {
      themeIcon.textContent = theme === "dark" ? "☀️" : "🌙";
    }
    localStorage.setItem("portfolio_theme", theme);
  };

  applyTheme(localStorage.getItem("portfolio_theme") || "dark");

  themeToggle?.addEventListener("click", () => {
    const nextTheme = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
    applyTheme(nextTheme);
  });

  // Sequential one-by-one reveal on page load
  const steps = document.querySelectorAll(".seq-step");
  steps.forEach((step, index) => {
    setTimeout(() => {
      step.classList.add("is-shown");
    }, 150 + index * 420);
  });

  // Cursor spotlight
  const cursorGlow = document.getElementById("cursorGlow");
  window.addEventListener(
    "pointermove",
    (e) => {
      if (!cursorGlow) return;
      cursorGlow.style.setProperty("--mx", `${e.clientX}px`);
      cursorGlow.style.setProperty("--my", `${e.clientY}px`);
    },
    { passive: true }
  );

  // 3D Tilt on Avatar Card
  const avatarStage = document.getElementById("avatarStage");
  const avatarCard = avatarStage?.querySelector(".avatar-card");
  if (avatarStage && avatarCard) {
    avatarStage.addEventListener("pointermove", (e) => {
      const rect = avatarStage.getBoundingClientRect();
      const x = (e.clientX - rect.left) / rect.width - 0.5;
      const y = (e.clientY - rect.top) / rect.height - 0.5;
      avatarCard.style.animation = "none";
      avatarCard.style.transform = `rotateX(${-y * 18}deg) rotateY(${x * 18}deg) scale(1.04)`;
    });

    avatarStage.addEventListener("pointerleave", () => {
      avatarCard.style.transform = "";
      avatarCard.style.animation = "";
    });
  }

  // Copy email
  const copyBtn = document.getElementById("copyEmailBtn");
  copyBtn?.addEventListener("click", async () => {
    const email = copyBtn.dataset.email;
    if (!email) return;
    try {
      await navigator.clipboard.writeText(email);
      const original = copyBtn.textContent;
      copyBtn.textContent = "تم النسخ ✓";
      setTimeout(() => {
        copyBtn.textContent = original;
      }, 1800);
    } catch {
      window.location.href = `mailto:${email}`;
    }
  });

  // Contact form AJAX
  const contactForm = document.getElementById("contactForm");
  const submitBtn = document.getElementById("submitBtn");
  const formStatus = document.getElementById("formStatus");

  contactForm?.addEventListener("submit", async (event) => {
    event.preventDefault();
    const csrfInput = contactForm.querySelector('input[name="csrfmiddlewaretoken"]');
    const formData = new FormData(contactForm);
    const endpoint = contactForm.dataset.url || "/contact/";

    const payload = {
      name: formData.get("name"),
      email: formData.get("email"),
      subject: formData.get("subject"),
      message: formData.get("message"),
    };

    submitBtn.disabled = true;
    formStatus.className = "form-status";
    formStatus.textContent = "جاري الإرسال...";

    try {
      const response = await fetch(endpoint, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": csrfInput ? csrfInput.value : "",
        },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      if (response.ok && data.ok) {
        formStatus.classList.add("is-ok");
        formStatus.textContent = data.message;
        contactForm.reset();
      } else {
        formStatus.classList.add("is-err");
        formStatus.textContent = data.error || "حدث خطأ أثناء الإرسال.";
      }
    } catch {
      formStatus.classList.add("is-err");
      formStatus.textContent = "تعذر الاتصال بالسيرفر، حاول مرة أخرى.";
    } finally {
      submitBtn.disabled = false;
    }
  });
})();
